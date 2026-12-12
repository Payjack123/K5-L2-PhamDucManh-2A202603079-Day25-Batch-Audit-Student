# TK-5 · lo2: lỗi từng box đã xác nhận

- **Mã vai:** P1
- **Lô:** lo2
- **Trạng thái:** Đã lưu các sửa trong fix_log.csv; chờ QC, chưa chốt lỗi cả lô hoặc nguyên nhân gốc.
- **Bằng chứng và xử lý:** Đã xem năm mẫu theo phân bổ điều chỉnh. Đổi SUV shape6813/s04f12 từ Truck sang Car, đánh dấu che khuất cho shape6827/6715/6811; giữ mọi tọa độ, góc và kích thước. Đối chứng Car shape6804 có vật thật và footprint phù hợp trong phạm vi quan sát. Hai Bus và số Truck ít chưa đủ kết luận lỗi cả class; không giãn Bus chỉ để lọt Bảng 4.3. Các thuộc tính pp_id gốc của năm box đều trống; CVAT-xxxx chỉ là mã truy vết nội bộ, không phải pp_id gốc.
- **Mức và mã lỗi:** Theo các dòng LO2-PHASE-DELEGATED-REVIEW trong audit_log.csv; không coi mẫu chưa rõ là OK.
- **Phạm vi:** 5 lượt đã xem; 145 box trong bản xuất. Không suy rộng tỷ lệ mẫu mục tiêu cho toàn bộ lô.
- **Đề nghị:** Đối chiếu class và che khuất trên mẫu có vật thật trước khi ước lượng phép sửa cả class. Kiểm thêm bằng mẫu QC trên bản nhãn cuối.
- **Nguồn:** audit_log.csv, fix_log.csv, lo2_fixed.json và batch_report_sau_sua.json.
