# TK-6 · lo3: lỗi từng box đã xác nhận

- **Mã vai:** P1
- **Lô:** lo3
- **Trạng thái:** Đã lưu các sửa trong fix_log.csv; chờ QC, chưa chốt lỗi cả lô hoặc nguyên nhân gốc.
- **Bằng chứng và xử lý:** Đã xem sáu mẫu, xóa Pedestrian pp735/s01f33 bao trụ/thiết bị cổng và Cyclist pp882/s01f33 bao cây/bụi. pp882 chỉ có Cam05 có hình chiếu trong ảnh; không ghi thành xác nhận hai camera. Car pp723 có vật thật và footprint phù hợp; đối chứng pp224, hướng Cyclist pp787 và tình trạng người đi/xe đỗ pp802 còn chưa đủ rõ, giữ nguyên. Không thay bất kỳ hình học hoặc thuộc tính nào của 181 box còn lại, không xoay cả class từ hướng Car lân cận.
- **Mức và mã lỗi:** Theo các dòng LO3-PHASE-DELEGATED-REVIEW trong audit_log.csv; không coi mẫu chưa rõ là OK.
- **Phạm vi:** 6 lượt đã xem; 181 box trong bản xuất. Không suy rộng tỷ lệ mẫu mục tiêu cho toàn bộ lô.
- **Đề nghị:** Đối chiếu class và che khuất trên mẫu có vật thật trước khi ước lượng phép sửa cả class. Kiểm thêm bằng mẫu QC trên bản nhãn cuối.
- **Nguồn:** audit_log.csv, fix_log.csv, lo3_fixed.json và batch_report_sau_sua.json.
