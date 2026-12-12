# TK-1 · Cyclist có dấu hiệu lệch vị trí đồng hướng

- **Mã vai:** P1
- **Lô:** lo1
- **Mức:** Chưa chốt; cần xác nhận T4 và tác động thực tế.
- **Trạng thái:** Mở, cần thêm bằng chứng; chưa có phản hồi của Coach.
- **Kiểu:** L-XY
- **Hiện tượng đo được:** 59 box đủ điểm trên đầu vào; vector trung vị VF (+0.2311; +0.2109) m, dài 0.3129 m; 79.66% đồng hướng; khác mốc liên lô 0.2989 m.
- **Bằng chứng:** batch_report.json và script_note.md; chưa có dòng quan sát tương ứng trong audit_log.csv để kết luận lỗi vật lý.
- **Ví dụ cần kiểm:** s03f49, p3 ở pre-label gốc, pp_id=231, Cyclist; mẫu bổ sung s04f15, p3, pp_id=732.
- **Tác động:** 69 Cyclist trên đầu vào trong 50 m; 59 box đủ điểm. Đây là phạm vi cần kiểm, không phải 69 lỗi đã xác nhận.
- **Đề nghị:** Kiểm điểm tràn footprint ở mẫu mục tiêu và đối chứng; kiểm hệ trục trước khi đo phép dịch. Chỉ thử một phép dịch khi mẫu cho cùng hiện tượng.
- **Đã làm:** Ba frame đầu lo1 đã có thao tác sửa; lo1_fixed.json có 153 box sau chuẩn hóa định dạng. Cảnh báo L-XY vẫn còn; chưa áp dụng phép dịch toàn class.
- **Giới hạn:** Số cờ script không phải số lỗi đã xác nhận. Chưa kiểm camera và chưa có kết quả QC cho phiếu này.
