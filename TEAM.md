# TEAM · Day 25

- Mã nhóm: SOLO
- Lớp: K5-L2
- Hình thức: làm cá nhân, một người phụ trách cả 6 lô.
- Trạng thái T2: nội dung đã được người học kiểm và duyệt; mốc khóa căn cứ commit/push kế hoạch trên GitHub.

Dùng mã vai `P1` trong nhật ký và khi mô tả lỗi. Cả ba vòng T4 do P1 thực hiện ở các thời điểm khác nhau; chưa có kiểm tra độc lập giữa ba người như mô hình nhóm của đề. Việc chấp nhận bài cá nhân theo hướng dẫn Coach.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603079 | Phạm Đức Mạnh | P1 | Kế hoạch, script, kiểm định và sửa lo1–lo6, QC, báo cáo, slide và nộp bài |

Thông tin cá nhân đối chiếu từ báo cáo Day 14 `report/individual/2A202603079_PhamDucManh.md` và cấu hình Day 13 `student = 2A202603079`.

## Chia vòng

| Vòng | Người thực hiện | Phạm vi | Cách thực hiện |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | P1 | lo1–lo6 | Đọc chỉ số, số mẫu và đối chứng; lập danh sách box cần xác nhận |
| 2 · Mở box và sửa | P1 | lo1–lo6 | Theo ngân sách trong audit_plan.md; mỗi lần mở ghi một dòng nhật ký |
| 3 · Xác minh sau sửa | P1 | lo1–lo6 | Dùng ít nhất 2 box khác sau mỗi phép sửa; ghi rõ đây là tự kiểm |

## Máy giữ dữ liệu và task CVAT

Máy cá nhân đồng thời là máy chung: giữ đủ `data/lo1` đến `data/lo6`, chạy script và QC. CVAT local: `http://localhost:8080`.

| Lô | Task | ID | Số frame | Người giữ task |
| --- | --- | ---: | ---: | --- |
| lo1 | D25-SOLO-lo1 | 42 | 6 | P1 |
| lo2 | D25-SOLO-lo2 | 43 | 6 | P1 |
| lo3 | D25-SOLO-lo3 | 44 | 6 | P1 |
| lo4 | D25-SOLO-lo4 | 45 | 6 | P1 |
| lo5 | D25-SOLO-lo5 | 46 | 6 | P1 |
| lo6 | D25-SOLO-lo6 | 47 | 6 | P1 |

T1 dùng riêng frame Day 24 `s05f01`, task 48/job 51; phần này không dùng ngân sách mở box của 6 lô Day 25.

## Phân công trách nhiệm

| Vai trò | Thành viên |
| --- | --- |
| Hướng dẫn, kế hoạch, mã lỗi, quyết định và nguyên nhân gốc | P1 |
| Script: `batch_checks.py`, công cụ sửa lô | P1 |
| Nhật ký, ngân sách, báo cáo lỗi model và phiếu lỗi | P1 |
| QC ≥ 60 box, mỗi lô ≥ 8 nếu đủ điều kiện; `qc.csv`, `decision.md` | P1 |
| Theo dõi mốc Git, slide, báo cáo cá nhân và nộp LMS | P1 |

Kế hoạch chi tiết ở [audit_plan.md](ket-qua/audit_plan.md). Ghi lại ít nhất một quyết định đã đổi sau khi mở box để đưa vào slide 4, khi có bằng chứng thực tế.

Lưu ý định dạng khi nộp: bộ kiểm tra `labkit/git_gate.py` hiện chỉ nhận MSSV toàn chữ số ở bảng thành viên và tên báo cáo, trong khi MSSV trong các bài cũ là `2A202603079`. Giữ nguyên mã đã xác minh ở bản nháp này; cần làm rõ định dạng với Coach trước mốc khóa/nộp.
