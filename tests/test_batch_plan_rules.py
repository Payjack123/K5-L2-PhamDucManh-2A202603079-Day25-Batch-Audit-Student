"""Behavior checks for the locked SOLO plan, using synthetic point clouds only."""
import importlib.util
import json
import math
from pathlib import Path
import tempfile
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("solo_batch_checks", ROOT / "src/batch_checks.py")
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)


def synthetic_scene():
    rng = np.random.default_rng(25)
    x, y = np.meshgrid(np.arange(-25, 25, 0.3), np.arange(-8, 8, 0.3))
    pieces = [np.c_[x.ravel(), y.ravel(), np.full(x.size, -1.7)]]
    for center in (-15, 0, 15):
        pieces.append(np.c_[rng.uniform(center-2.2, center+2.2, 600), rng.uniform(-0.9, 0.9, 600), rng.uniform(-1.7, -0.2, 600)])
        pieces.append(np.c_[rng.uniform(center-1, center+1, 180), rng.uniform(2.7, 3.3, 180), rng.uniform(-1.7, 0, 180)])
    points = np.vstack(pieces)
    return np.c_[points, np.zeros(len(points))].astype("<f4")


def frame_boxes():
    boxes = []
    for x in (-15, 0, 15):
        boxes.append(dict(label="Car", x=x, y=0, z=-0.95, length=4.4, width=1.8, height=1.5, yaw=0, score=None))
        boxes.append(dict(label="Cyclist", x=x, y=3, z=-0.85, length=2, width=0.6, height=1.7, yaw=0, score=0.8))
    return boxes


class PlannedBatchRulesTest(unittest.TestCase):
    def setUp(self):
        parent = ROOT / "local" / "synthetic-batch-tests"
        parent.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=parent)
        self.folder = Path(self.temp.name).resolve()
        self.assertTrue(self.folder.is_relative_to(parent.resolve()))

    def tearDown(self):
        # Verify the exact resolved target before TemporaryDirectory recursively removes it.
        self.assertTrue(self.folder.is_relative_to((ROOT / "local" / "synthetic-batch-tests").resolve()))
        self.temp.cleanup()

    def run_case(self, change=lambda lot, box: None, frames=4):
        cloud = synthetic_scene()
        for n in range(1, 7):
            lot = self.folder / f"lo{n}"
            (lot / "lidar").mkdir(parents=True)
            doc = {"frames": {}}
            for frame in (f"s01f{i:02d}" for i in range(frames)):
                boxes = frame_boxes()
                for box in boxes:
                    change(n, box)
                doc["frames"][frame] = boxes
                cloud.tofile(lot / "lidar" / f"{frame}.bin")
            (lot / "prelabel.json").write_text(json.dumps(doc), encoding="utf-8")
        return checks.run(checks.find_lots(self.folder))[0]

    def test_distinct_injected_errors_are_separated_from_clean_lots(self):
        def change(lot, box):
            if box["label"] == "Car":
                if lot == 2:
                    box["length"] *= 1.4
                if lot == 3:
                    box["x"] += 1.0
                if lot == 5:
                    box["z"] += 0.6
            elif lot == 4:
                box["yaw"] = math.pi
        report = self.run_case(change)
        flags = {name: set() for name in (f"lo{i}" for i in range(1, 7))}
        for row in report:
            if row["flag"]:
                flags[row["lot"]].add(row["type"])
        self.assertEqual(flags, {"lo1": set(), "lo2": {"L-SIZE"}, "lo3": {"L-XY"}, "lo4": {"L-YAW"}, "lo5": {"L-Z"}, "lo6": set()})

    def test_shared_model_bias_is_not_claimed_as_a_lot_outlier(self):
        def change(lot, box):
            if box["label"] == "Car":
                box["length"] *= 1.4
                box["x"] += 1.0
                box["z"] += 0.6
            else:
                box["yaw"] = math.pi
        self.assertTrue(all(not row["flag"] for row in self.run_case(change)))

    def test_nine_pairs_are_reported_as_insufficient_not_as_no_defect(self):
        report = self.run_case(lambda lot, box: box.update(yaw=math.pi) if lot == 4 and box["label"] == "Cyclist" else None, frames=3)
        entry = next(row for row in report if row["lot"] == "lo4")
        self.assertFalse(entry["flag"])
        rule = next(rule for rule in entry["evidence"]["evaluations"] if rule["rule"] == "batch_rule_heading")
        self.assertEqual(rule["evidence"]["classes"]["Cyclist"]["status"], "insufficient_samples")

    def test_class_without_peer_lots_is_not_automatically_flagged(self):
        def change(lot, box):
            if lot == 1 and box["label"] == "Car":
                box.update(label="Truck", length=20)
        entry = next(row for row in self.run_case(change) if row["lot"] == "lo1")
        self.assertFalse(entry["flag"])
        rule = next(rule for rule in entry["evidence"]["evaluations"] if rule["rule"] == "batch_rule_size")
        self.assertEqual(rule["evidence"]["classes"]["Truck"]["status"], "insufficient_peer_lots")

    def test_heading_neighbors_do_not_cross_frame_boundaries(self):
        car = dict(frame_boxes()[0], frame="s01f00", box_id="p1")
        cyclist = dict(frame_boxes()[1], frame="s01f01", box_id="p1", yaw=math.pi)
        ctx = checks.LotContext(self.folder, [car, cyclist])
        self.assertIsNone(ctx.heading_difference(cyclist))

    def test_reported_vf_offset_is_converted_from_native_kitti_axes(self):
        box = dict(frame_boxes()[0], frame="s01f00", box_id="p1", l=4.4, w=1.8, h=1.5)

        class MeasuredContext:
            @staticmethod
            def ground_z(box): return -1.7
            @staticmethod
            def xy_offset(box): return (0.4, -0.2)
            @staticmethod
            def heading_difference(box): return None
            @staticmethod
            def points_in(box): return np.zeros((20, 4))
            @staticmethod
            def key(box): return box["frame"], box["box_id"]

        xy = checks.summarize_lot([box], MeasuredContext(), {})["Car"]["xy"]
        self.assertEqual(xy["median_vector_kitti"], [0.4, -0.2])
        self.assertEqual(xy["median_vector_vf"], [-0.2, -0.4])
        self.assertAlmostEqual(xy["median_norm"], math.hypot(0.4, -0.2))
        self.assertEqual(xy["coherent_ratio"], 1.0)


if __name__ == "__main__":
    unittest.main()
