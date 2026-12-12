# TK-4 · Box ma ở vùng xe mang cảm biến, gương xe buýt và bụi cây

- **Mã vai:** P1
- **Lô:** lo1, lo4 và lo6
- **Mức:** chinh trên tám box đã xác nhận.
- **Trạng thái:** Tám box đã xóa; chờ QC và tìm các trường hợp tương tự trong mẫu hợp lệ.
- **Kiểu:** E6.
- **Bằng chứng:** Car pp400/s01f43 bao vùng xe gắn cảm biến, không có xe mục tiêu riêng trên Cam01/Cam03. Cyclist pp776/s05f41 nằm vào phần gương/đầu xe buýt trên Cam05/Cam06. Cyclist pp152/s03f57 bao bụi cây trên Cam07/Cam08; LiDAR tạo cụm điểm hình bụi cây, không có người/xe hai bánh riêng.
- **Tác động đo được:** Đã xóa ba Car và năm Cyclist ở ba lô; phiên lo1 từ 153 thành 150, lo4 từ 170 thành 168, lo6 từ 192 thành 189 box. Không suy rộng các mẫu thành tỷ lệ E6 của cả lô.
- **Đã làm:** Xóa đúng tám shape đã đối chiếu; các box khác chưa có bằng chứng E6 được giữ. Thử dịch độ cao không sửa được lỗi phân loại vật thể này.
- **Đề nghị:** Đội model kiểm false positive trên phản xạ xe, bộ phận bus và cây bụi; đối chiếu mẫu khó trước khi dùng confidence hoặc số điểm để tự quyết định.
- **Giới hạn:** Xe buýt thật xuất hiện trong ảnh nhưng chưa đo được hộp Bus hoàn chỉnh để thêm nhãn E5; ghi là nghi vấn cần kiểm, không tự thêm box từ kích thước phỏng đoán. Chưa có QC cuối cho toàn bộ lo6.


Lo4 bổ sung hai E6 đã xóa: pp777/s02f06 (vùng xe mang cảm biến, Cam01/Cam03) và pp255/s02f06 (đảo giao thông/cột đường, Cam05/Cam09). Tổng số E6 đã xác nhận và xóa trong phiếu là năm, gồm hai ở lo4 và ba ở lo6; không suy rộng tỷ lệ này cho toàn bộ dữ liệu. Lo4 từ 170 còn 168 box, lo6 từ 192 còn 189 box.


Lo1 bổ sung ba E6 cây/bụi: pp676/s05f39 (Cam05/Cam06), pp231/s03f49 (Cam08/Cam09) và pp658/s05f39 (Cam07/Cam08). Tổng hiện tại tám E6 đã xác nhận, gồm lo1=3, lo4=2 và lo6=3. Các số năm box ở đoạn lo4 phía trên là mốc lịch sử trước phiên lo1, không phải tổng hiện tại. Chưa có QC cuối cho cả sáu lô.
