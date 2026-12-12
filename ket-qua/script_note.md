# Ghi chú script · SOLO

Mã vai P1. Quy tắc theo kế hoạch đã duyệt và push ở commit `02761ad` trước lần phân tích sáu lô. Đây là các cảnh báo tự động, chưa phải chẩn đoán đã xác nhận bằng CVAT hoặc quyết định Release/Hold/Rework.

## 1. Quy tắc và ngưỡng

Script `src/batch_checks.py` tính theo từng class trong từng lô, chỉ lấy box trong bán kính ngang tối đa 50 m. Mỗi phép so sánh dùng trung vị của ít nhất hai lô khác có cùng class đủ mẫu, loại chính lô đang xét khỏi mốc đối chiếu.

| Mã | Điều kiện cảnh báo theo kế hoạch |
| --- | --- |
| L-Z | Ít nhất 10 box có nền hợp lệ; trị tuyệt đối trung vị đáy trừ nền > 0,30 m; ít nhất 60% cùng dấu vượt 0,30 m; lệch mốc liên lô ít nhất 0,20 m |
| L-SIZE | Ít nhất 10 box/class; trung vị một cạnh ngoài Bảng 4.3; ít nhất 60% box ra cùng phía; cạnh lệch mốc liên lô trên 15% |
| L-XY | Ít nhất 10 box có ≥ 15 điểm bên trong; vector trung vị trong trục VF dài > 0,30 m; ≥ 60% vector đồng hướng trong góc 45 độ; vector khác mốc liên lô > 0,20 m |
| L-YAW | Ít nhất 10 cặp Cyclist–Car gần nhất trong cùng frame, khoảng cách ≤ 8 m; tỷ lệ lệch yaw > 135 độ ≥ 60%; cao hơn mốc liên lô ít nhất 0,30 |

Trung vị dài/rộng/cao, tỷ lệ trong bảng, số điểm, nền hợp lệ, vector cục bộ theo yaw, tỷ lệ cảnh báo và bảng theo khoảng cách đều có trong `evidence.statistics`. Mã E1/E2/E3/E6/E7 là ứng viên do quy tắc đo; E4/E5/E8 ghi chưa đo, không gán tỷ lệ 0 để suy ra đã đạt.

Class ít mẫu hoặc không đủ lô đối chiếu có trạng thái `insufficient_samples` hoặc `insufficient_peer_lots`. `L-NONE` nghĩa là chưa vượt các điều kiện cảnh báo đã đăng ký, không đồng nghĩa mọi class đều đủ bằng chứng hoặc mọi box đều đúng.

## 2. Kết quả lần chạy đầu

```powershell
python -X utf8 src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
```

Đầu vào có 1.092 box; sau lọc 50 m còn 1.060 box. Có 1.228 dòng cảnh báo trên 900 box duy nhất; một box có thể có nhiều mã. Số dòng theo mã: E1=32, E2=400, E3=66, E6=50, E7=680. Đây không phải số lỗi đã được người học xác nhận và không phải số lượt mở box.

| Lô | Box trong 50 m | Cảnh báo cả lô | Bằng chứng chính |
| --- | ---: | --- | --- |
| lo1 | 219 | L-XY, Cyclist | 59 box đủ điểm; vector trung vị VF (+0,2311; +0,2109) m, tương ứng KITTI (-0,2109; +0,2311) m; dài 0,3129 m; 79,66% đồng hướng; khác mốc liên lô 0,2989 m |
| lo2 | 114 | Chưa vượt ngưỡng | Truck còn 8 box, Bus 2 box; chỉ 3 cặp hướng Cyclist–Car nên các phần này thiếu mẫu |
| lo3 | 183 | Chưa vượt ngưỡng | Đã có thống kê và mẫu số trong báo cáo; vẫn cần box đối chứng để tránh bỏ sót |
| lo4 | 170 | Chưa vượt ngưỡng | Car có kích thước nhỏ, cần kiểm tra trường hợp sát ngưỡng ở mục 4 |
| lo5 | 182 | Chưa vượt ngưỡng | 23 cặp hướng, tỷ lệ ngược 3/23 = 13,04%; không đạt ngưỡng 60% |
| lo6 | 192 | L-Z, Car và Cyclist | Car: 117 nền hợp lệ, trung vị residual +0,5178 m, 76,92% lệch dương; Cyclist: 56 nền hợp lệ, residual +0,5547 m, 71,43% lệch dương |

## 3. Cảnh báo nhầm và giới hạn chưa xác nhận

Ở lần đo T3 ban đầu, chưa có quan sát T4 được ghi để xác nhận cảnh báo nhầm. Sau đó P1 xác nhận đã sửa ba frame đầu lo1, gồm xóa box không có vật thật, chỉnh vị trí/kích thước và đổi class. Nhật ký từng lượt và liên hệ giữa các thao tác đó với cảnh báo cả lô vẫn chờ đối chiếu; chưa gọi cảnh báo cả lô nào là đúng hoặc sai chắc chắn.

- Nền lấy từ vòng ngoài footprint có thể thấp hơn nền ngay dưới vật. Ở T1 trước khi người học kiểm, phép hạ box Cyclist 0,9537 m làm số điểm trong box giảm từ 66 xuống 34 dù hết cờ E2. Vì vậy hết cờ độ cao không đủ để giữ phép sửa.
- Trung vị điểm trong box dễ lệch về mặt vật nhìn thấy. E7 có 680 dòng, cần xác nhận bằng hình học điểm tràn mép và box đối chứng; không coi cả 680 dòng là lỗi tâm thật.
- Cyclist và Car gần nhau có thể đang đi khác hướng thật. L-YAW cần ít nhất hai lần xem camera theo kế hoạch.
- Điểm thưa không tự chứng minh là box ma. Class, vật bị bỏ sót và đánh dấu che khuất vẫn cần lượt kiểm riêng.

## 4. Điểm có thể bỏ sót và cách bù bằng lượt mở box

Lo4 có 135 Car, trung vị dài × rộng × cao là 3,5398 × 1,4863 × 1,2741 m. Cả 135 box đều có ít nhất một cạnh ngoài Bảng 4.3; tỷ lệ thấp hơn cận lần lượt 79,26%, 100% và 93,33%. Tuy nhiên, độ lệch tương đối của ba trung vị so với mốc liên lô lần lượt chỉ 12,34%, 14,42% và 14,81%, chưa vượt ngưỡng **trên 15%** đã khóa. Script vì vậy không phát L-SIZE.

Đây là trường hợp ưu tiên kiểm tra ở lo4 bằng các lượt có mục tiêu trong ngân sách đã có, chưa phải kết luận lo4 bị cài lỗi. Không đổi ngưỡng gốc sau khi nhìn kết quả để ép cảnh báo; nếu có thay đổi cách kiểm sau khóa phải ghi giờ và lý do trong kế hoạch.

Các class nhỏ và lô ít cặp hướng cần ghi thiếu bằng chứng. Mẫu CVAT được chọn theo ngân sách T4, có box đối chứng và ít nhất hai box khác khi xác minh sau sửa. Script chưa tự sửa hoặc mở box nào; `audit_log.csv` chưa có lượt mở được ghi.

## 5. Kiểm tra code

Đã đạt 6 kiểm tra mới bằng point cloud mô phỏng: tách đúng bốn kiểu lỗi cài riêng; không nhầm sai lệch chung của model thành lỗi riêng của lô; thiếu 10 cặp thì ghi thiếu mẫu; thiếu lô đối chiếu thì chưa kết luận; láng giềng không lấy từ frame khác; đổi đúng vector ngang từ trục KITTI của dữ liệu sang VF.

Năm kiểm tra công cụ có sẵn trong `tests/test_tools.py` cũng đạt, gồm phát hiện lô bị nâng, sửa rồi hết cờ, lấy mẫu QC theo seed, checkpoint và đếm ngân sách. Trên Windows chạy test với `PYTHONUTF8=1` để tiến trình con in tiếng Việt đúng mã hóa.

```powershell
$env:PYTHONUTF8 = '1'
python -m unittest discover -s tests -p test_batch_plan_rules.py -v
python -m unittest discover -s tests -p test_tools.py -v
```

## 6. Hệ trục của gói Day 25

BIN và cuboid trong sáu task dùng trục KITTI: x trước, y trái, z lên. Đổi vector về VF theo `(x_VF, y_VF) = (y_KITTI, -x_KITTI)`. Bản báo cáo đã sửa tên hệ trục cho đúng: `median_vector_kitti` giữ vector gốc; `median_vector_vf` và `peer_vector_vf` là vector đã đổi trục. Độ dài, tỷ lệ đồng hướng và kết quả cảnh báo giữ nguyên; không đổi ngưỡng kế hoạch T2. Đây là vector giữa điểm trong box và tâm box, chưa phải tham số dịch được phép áp dụng khi chưa xác nhận T4.
