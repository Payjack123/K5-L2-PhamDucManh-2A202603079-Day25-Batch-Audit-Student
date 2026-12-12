# TK-3 · Kích thước Car ở lo4: chưa đủ bằng chứng để giữ sửa cả class

- **Mã vai:** P1
- **Lô:** lo4
- **Mức:** Chưa chốt E3; hai E6 đã thấy được ghi riêng trong TK-4.
- **Trạng thái:** Cần thêm bằng chứng; bản thử kích thước bị loại, không áp dụng CVAT.
- **Kiểu:** E3 nghi vấn; H2/L-SIZE chưa đạt điều kiện số đo đã khóa.
- **Số liệu đầu vào:** 135 Car, trung vị l/w/h = 3,5398/1,4863/1,2741 m; lệch mốc liên lô 12,34%/14,42%/14,81%, đều chưa vượt 15%. Không đổi ngưỡng sau khi thấy kết quả.
- **Mẫu:** pp777/s02f06 là vùng xe mang cảm biến; pp1/s03f52 bị che nhiều; pp691/s04f27 và pp324/s02f27 chưa đủ tách kích thước với lệch tâm/che khuất. Hai mẫu kiểm khác pp255/s02f06 và pp792/s03f52 cho thấy E6 ở đảo giao thông và một xe bị hàng cây che phần lớn thân.
- **Đã thử:** Trong local/, tăng l/w/h 1/0,85, giữ đáy, trên 130 Car ngoài vùng sát cảm biến; không mất điểm cũ, tổng điểm trong box 16.166 → 38.474.
- **Kết quả:** Số điểm tăng và trung vị gần chuẩn chưa đủ chứng minh sửa đúng. Chưa từng áp dụng phép tăng kích thước lên CVAT; chỉ xóa hai E6 đã xác nhận. Bản lo4_fixed.json có 168 box, hình học các box giữ lại không đổi.
- **Đề nghị:** Kiểm mẫu có thân xe rõ và ghi cả trạng thái che khuất trước khi ước lượng tỷ lệ sửa chung. Chưa chốt lỗi cả lô, nguyên nhân gốc hoặc Release khi chưa QC.
- **Nguồn:** Sáu lượt lo4 trong audit_log.csv, fix_log.csv, lo4_fixed.json và batch_report_sau_sua.json; các bản thử giữ trong local/.
