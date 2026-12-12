"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
SOLO implements the four pre-registered lot hypotheses in audit_plan.md: height, size,
horizontal shift and Cyclist heading. Cross-lot references exclude the lot being tested.
All flags are candidates for inspection, never automatic release or editing decisions.
"""

import argparse
from collections import Counter
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0
MIN_CLASS = 10
MIN_PEERS = 2
MIN_XY_POINTS = 15
MIN_FRACTION = 0.60
GROUND_SHIFT = 0.30
PEER_SHIFT = 0.20
SIZE_SHIFT = 0.15
YAW_DIFFERENCE = math.radians(135)
YAW_PEER_SHIFT = 0.30
MEASURED_CODES = ("E1", "E2", "E3", "E6", "E7")


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}
        self._inside = {}
        self._ground = {}
        self._offsets = {}
        self._headings = {}
        self.statistics = {}
        self.all_statistics = {}
        self.name = self.lot_dir.name

    @staticmethod
    def key(box):
        return box["frame"], box.get("box_id", id(box))

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            points = np.fromfile(path, dtype="<f4").reshape(-1, 4)
            self._points[frame] = points[np.isfinite(points[:, :3]).all(axis=1)]
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        key = self.key(box)
        if key not in self._inside:
            pts, u, v = self.footprint(box)
            self._inside[key] = pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]
        return self._inside[key]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        key = self.key(box)
        if key in self._ground:
            return self._ground[key]
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            self._ground[key] = None
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            self._ground[key] = None
            return None
        self._ground[key] = ground
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]

    def xy_offset(self, box):
        key = self.key(box)
        if key not in self._offsets:
            points = self.points_in(box)
            self._offsets[key] = None if len(points) < MIN_XY_POINTS else tuple(
                float(value) for value in np.median(points[:, :2], axis=0) - [box["x"], box["y"]]
            )
        return self._offsets[key]

    def heading_difference(self, box):
        key = self.key(box)
        if key not in self._headings:
            cars = [other for other in self.neighbors(box, 8.0) if other["label"] == "Car"] if box["label"] == "Cyclist" else []
            if cars:
                car = min(cars, key=lambda other: (math.hypot(other["x"] - box["x"], other["y"] - box["y"]), other["box_id"]))
                delta = abs(box["yaw"] - car["yaw"]) % math.tau
                self._headings[key] = min(delta, math.tau - delta)
            else:
                self._headings[key] = None
        return self._headings[key]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


def rule_heading_candidate(box, ctx):
    difference = ctx.heading_difference(box)
    return ["E1"] if difference is not None and difference > YAW_DIFFERENCE else []


def rule_center_candidate(box, ctx):
    offset = ctx.xy_offset(box)
    return ["E7"] if offset is not None and math.hypot(*offset) > GROUND_SHIFT else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def median_or_none(values):
    return float(statistics.median(values)) if values else None


def summarize_lot(boxes, ctx, codes):
    """Aggregate measurements only; no camera checks or release decisions are inferred."""
    result = {}
    for cls in SIZES:
        group = [box for box in boxes if box["label"] == cls]
        if not group:
            continue
        n = len(group)
        residuals = [base(box) - ground for box in group if (ground := ctx.ground_z(box)) is not None]
        offsets = [offset for box in group if (offset := ctx.xy_offset(box)) is not None]
        vector = [median_or_none([offset[i] for offset in offsets]) for i in (0, 1)]
        norm = math.hypot(*vector) if offsets else None
        coherent = sum(math.hypot(*offset) > 1e-9 and
                       sum(offset[i] * vector[i] for i in (0, 1)) / (math.hypot(*offset) * norm) >= math.cos(math.pi / 4)
                       for offset in offsets) / len(offsets) if offsets and norm > 1e-9 else 0.0
        local = [(math.cos(box["yaw"]) * delta[0] + math.sin(box["yaw"]) * delta[1],
                  -math.sin(box["yaw"]) * delta[0] + math.cos(box["yaw"]) * delta[1])
                 for box in group if (delta := ctx.xy_offset(box)) is not None]
        headings = [value for box in group if (value := ctx.heading_difference(box)) is not None]
        counts = Counter(code for box in group for code in codes.get(ctx.key(box), set()))
        denominators = {"E1": len(headings), "E2": len(residuals), "E3": n, "E6": n, "E7": len(offsets)}
        ranges = {}
        for label, low, high in (("0-15m", 0, 15), ("15-30m", 15, 30), ("30-50m", 30, 50.0000001)):
            band = [box for box in group if low <= math.hypot(box["x"], box["y"]) < high]
            band_counts = Counter(code for box in band for code in codes.get(ctx.key(box), set()))
            ranges[label] = {"n": len(band), "candidate_counts": {code: band_counts[code] for code in MEASURED_CODES}}
        result[cls] = {
            "n": n, "median_base": median_or_none([base(box) for box in group]),
            "median_size": {axis: median_or_none([box[axis] for box in group]) for axis in "lwh"},
            "inside_table_ratio": sum(all(low <= box[axis] <= high for axis, (low, high) in zip("lwh", SIZES[cls])) for box in group) / n,
            "outside_size_ratio": {axis: {"below": sum(box[axis] < low for box in group) / n,
                                          "above": sum(box[axis] > high for box in group) / n}
                                   for axis, (low, high) in zip("lwh", SIZES[cls])},
            "median_point_count": median_or_none([len(ctx.points_in(box)) for box in group]),
            "ground": {"n": len(residuals), "missing": n - len(residuals), "median_residual": median_or_none(residuals),
                       "positive_ratio": sum(value > GROUND_SHIFT for value in residuals) / len(residuals) if residuals else None,
                       "negative_ratio": sum(value < -GROUND_SHIFT for value in residuals) / len(residuals) if residuals else None},
            # The supplied BIN and CVAT cuboids use KITTI axes. Inverse of
            # KITTI=(-VF_y, VF_x): VF=(KITTI_y, -KITTI_x).
            "xy": {"n": len(offsets), "median_vector_kitti": vector if offsets else None,
                   "median_vector_vf": [vector[1], -vector[0]] if offsets else None, "median_norm": norm,
                   "coherent_ratio": coherent, "median_vector_local": [median_or_none([o[i] for o in local]) for i in (0, 1)] if local else None},
            "heading": {"n": len(headings), "missing": n - len(headings) if cls == "Cyclist" else 0,
                        "opposite_ratio": sum(value > YAW_DIFFERENCE for value in headings) / len(headings) if headings else None},
            "candidate_rates": {code: {"count": counts[code], "eligible": denominators[code],
                                       "rate": counts[code] / denominators[code] if denominators[code] else None} for code in MEASURED_CODES},
            "by_range": ranges,
        }
    return result


def peer_classes(ctx, cls, section=None):
    peers = {}
    for name, classes in ctx.all_statistics.items():
        if name == ctx.name or cls not in classes:
            continue
        metric = classes[cls][section] if section else classes[cls]
        if metric["n"] >= MIN_CLASS:
            peers[name] = metric
    return peers


def measurement_status(n, peers, candidate):
    return ("insufficient_samples" if n < MIN_CLASS else "insufficient_peer_lots" if len(peers) < MIN_PEERS
            else "candidate_requires_visual_confirmation" if candidate else "below_threshold")


def batch_result(kind, classes, thresholds):
    flag = any(value["candidate"] for value in classes.values())
    return {"flag": flag, "type": kind if flag else "L-NONE",
            "evidence": {"classes": classes, "thresholds": thresholds, "min_class_n": MIN_CLASS,
                         "min_peer_lots": MIN_PEERS, "requires_visual_confirmation": True}}


def batch_rule_base(lot, ctx):
    classes = {}
    for cls, metric in ctx.statistics.items():
        value = metric["ground"]
        peers = peer_classes(ctx, cls, "ground")
        baseline = median_or_none([p["median_residual"] for p in peers.values()])
        residual = value["median_residual"]
        ratio = value["positive_ratio"] if residual is not None and residual > 0 else value["negative_ratio"]
        difference = abs(residual - baseline) if residual is not None and baseline is not None else None
        candidate = bool(value["n"] >= MIN_CLASS and len(peers) >= MIN_PEERS and abs(residual) > GROUND_SHIFT
                         and ratio >= MIN_FRACTION and difference >= PEER_SHIFT)
        classes[cls] = {**value, "peer_median_residual": baseline, "peer_lots": list(peers), "peer_difference": difference,
                        "same_sign_ratio": ratio, "candidate": candidate, "status": measurement_status(value["n"], peers, candidate),
                        "reference_base": REF_BASE[cls], "reference_base_warning": abs(metric["median_base"] - REF_BASE[cls]) > 0.25}
    result = batch_result("L-Z", classes, {"median_residual_abs_gt_m": GROUND_SHIFT, "same_sign_ratio_ge": MIN_FRACTION, "peer_difference_ge_m": PEER_SHIFT})
    for cls, metric in ctx.statistics.items():
        result["evidence"].update({f"median_base_{cls.lower()}": metric["median_base"], f"n_{cls.lower()}": metric["n"]})
    return result


def batch_rule_size(lot, ctx):
    classes = {}
    for cls, metric in ctx.statistics.items():
        peers = peer_classes(ctx, cls)
        axes = {}
        for axis, (low, high) in zip("lwh", SIZES[cls]):
            value = metric["median_size"][axis]
            baseline = median_or_none([p["median_size"][axis] for p in peers.values()])
            direction = "below" if value < low else "above" if value > high else None
            ratio = metric["outside_size_ratio"][axis][direction] if direction else 0.0
            change = abs(value / baseline - 1) if baseline is not None else None
            candidate = bool(metric["n"] >= MIN_CLASS and len(peers) >= MIN_PEERS and direction
                             and ratio >= MIN_FRACTION and change > SIZE_SHIFT)
            axes[axis] = {"median": value, "table_range": [low, high], "direction": direction, "outside_same_side_ratio": ratio,
                          "peer_median": baseline, "relative_difference": change, "candidate": candidate}
        candidate = any(value["candidate"] for value in axes.values())
        classes[cls] = {"n": metric["n"], "axes": axes, "peer_lots": list(peers), "candidate": candidate,
                        "status": measurement_status(metric["n"], peers, candidate)}
    return batch_result("L-SIZE", classes, {"outside_same_side_ratio_ge": MIN_FRACTION, "relative_peer_difference_gt": SIZE_SHIFT})


def batch_rule_xy(lot, ctx):
    classes = {}
    for cls, metric in ctx.statistics.items():
        value = metric["xy"]
        peers = peer_classes(ctx, cls, "xy")
        baseline = [median_or_none([p["median_vector_vf"][i] for p in peers.values()]) for i in (0, 1)] if peers else None
        difference = math.dist(value["median_vector_vf"], baseline) if value["n"] and baseline else None
        candidate = bool(value["n"] >= MIN_CLASS and len(peers) >= MIN_PEERS and value["median_norm"] > GROUND_SHIFT
                         and value["coherent_ratio"] >= MIN_FRACTION and difference > PEER_SHIFT)
        classes[cls] = {**value, "peer_vector_vf": baseline, "peer_lots": list(peers), "peer_difference_m": difference,
                        "candidate": candidate, "status": measurement_status(value["n"], peers, candidate)}
    return batch_result("L-XY", classes, {"median_vector_norm_gt_m": GROUND_SHIFT, "coherent_ratio_ge": MIN_FRACTION,
                                         "peer_vector_difference_gt_m": PEER_SHIFT, "min_points_inside": MIN_XY_POINTS})


def batch_rule_heading(lot, ctx):
    classes = {}
    metric = ctx.statistics.get("Cyclist")
    if metric:
        value = metric["heading"]
        peers = peer_classes(ctx, "Cyclist", "heading")
        baseline = median_or_none([p["opposite_ratio"] for p in peers.values()])
        difference = value["opposite_ratio"] - baseline if value["n"] and baseline is not None else None
        candidate = bool(value["n"] >= MIN_CLASS and len(peers) >= MIN_PEERS and value["opposite_ratio"] >= MIN_FRACTION
                         and difference >= YAW_PEER_SHIFT)
        classes["Cyclist"] = {**value, "peer_ratio": baseline, "peer_lots": list(peers), "peer_difference": difference,
                              "candidate": candidate, "status": measurement_status(value["n"], peers, candidate)}
    return batch_result("L-YAW", classes, {"neighbor_radius_m": 8, "yaw_difference_gt_deg": 135,
                                          "opposite_ratio_ge": MIN_FRACTION, "peer_ratio_difference_ge": YAW_PEER_SHIFT,
                                          "camera_confirmations_required": 2})


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    measured = {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        ctx.name = name
        codes = {}
        for box in boxes:
            for rule_name, rule in box_rules:
                found = rule(box, ctx)
                codes.setdefault(ctx.key(box), set()).update(found)
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name) for code in found)
        ctx.statistics = summarize_lot(boxes, ctx, codes)
        measured[name] = boxes, ctx
        table.extend(class_table(name, boxes))
    all_statistics = {name: ctx.statistics for name, (_, ctx) in measured.items()}
    for name, (boxes, ctx) in measured.items():
        ctx.all_statistics = all_statistics
        entries = []
        evaluations = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            evaluations.append({"rule": rule_name, **result})
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": {**result.get("evidence", {}), "statistics": ctx.statistics,
                                             "unmeasured_codes": ["E4", "E5", "E8"], "max_range_m": MAX_RANGE}, "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE",
                                  "evidence": {"statistics": ctx.statistics, "evaluations": evaluations,
                                               "unmeasured_codes": ["E4", "E5", "E8"], "max_range_m": MAX_RANGE}}])
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
