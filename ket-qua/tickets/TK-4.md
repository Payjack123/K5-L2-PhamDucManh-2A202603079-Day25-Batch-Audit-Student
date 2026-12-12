# TK-4 · Box ma ở vùng xe mang cảm biến, gương xe buýt và bụi cây

- **Mã vai:** P1
- **Lô:** lo4 và lo6
- **Mức:** chinh trên năm box đã xác nhận.
- **Trạng thái:** Năm box đã xóa; chờ QC và tìm các trường hợp tương tự trong mẫu hợp lệ.
- **Kiểu:** E6.
- **Bằng chứng:** Car pp400/s01f43 bao vùng xe gắn cảm biến, không có xe mục tiêu riêng trên Cam01/Cam03. Cyclist pp776/s05f41 nằm vào phần gương/đầu xe buýt trên Cam05/Cam06. Cyclist pp152/s03f57 bao bụi cây trên Cam07/Cam08; LiDAR tạo cụm điểm hình bụi cây, không có người/xe hai bánh riêng.
- **Tác động đo được:** Đã xóa ba Car và hai Cyclist ở hai lô; lo4 từ 170 thành 168 box, lo6 từ 192 thành 189 box. Không suy rộng ba mẫu thành tỷ lệ E6 của cả lô.
- **Đã làm:** Xóa đúng năm shape đã đối chiếu; các box khác chưa có bằng chứng E6 được giữ. Thử dịch độ cao không sửa được lỗi phân loại vật thể này.
- **Đề nghị:** Đội model kiểm false positive trên phản xạ xe, bộ phận bus và cây bụi; đối chiếu mẫu khó trước khi dùng confidence hoặc số điểm để tự quyết định.
- **Giới hạn:** Xe buýt thật xuất hiện trong ảnh nhưng chưa đo được hộp Bus hoàn chỉnh để thêm nhãn E5; ghi là nghi vấn cần kiểm, không tự thêm box từ kích thước phỏng đoán. Chưa có QC cuối cho toàn bộ lo6.


Lo4 bổ sung hai E6 đã xóa: pp777/s02f06 (vùng xe mang cảm biến, Cam01/Cam03) và pp255/s02f06 (đảo giao thông/cột đường, Cam05/Cam09). Tổng số E6 đã xác nhận và xóa trong phiếu là năm, gồm hai ở lo4 và ba ở lo6; không suy rộng tỷ lệ này cho toàn bộ dữ liệu. Lo4 từ 170 còn 168 box, lo6 từ 192 còn 189 box.
