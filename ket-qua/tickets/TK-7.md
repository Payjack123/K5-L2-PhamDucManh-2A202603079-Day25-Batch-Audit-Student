# TK-7 · lo5: lỗi từng box đã xác nhận

- **Mã vai:** P1
- **Lô:** lo5
- **Trạng thái:** Đã lưu các sửa trong fix_log.csv; chờ QC, chưa chốt lỗi cả lô hoặc nguyên nhân gốc.
- **Bằng chứng và xử lý:** Đã xem sáu mẫu; xóa bốn E6 pp207/364 (Cyclist), pp634 (Pedestrian) và pp316 (Car), đều bao cây hoặc dải phân cách. Đối chứng Car pp851 có vật thật nhưng bị xe khác che, đã bật occluded=true. Mẫu pp234 bị hàng cây che, chưa đủ tách box ma với vật khuất/lệch tâm nên giữ nguyên. Không xoay Cyclist cả class từ hướng xe Car và không sửa độ cao của box ma. Toàn bộ hình học các box giữ lại không đổi; bản xuất còn 178 box.
- **Mức và mã lỗi:** Theo các dòng LO5-PHASE-DELEGATED-REVIEW trong audit_log.csv; không coi mẫu chưa rõ là OK.
- **Phạm vi:** 6 lượt đã xem; 178 box trong bản xuất. Không suy rộng tỷ lệ mẫu mục tiêu cho toàn bộ lô.
- **Đề nghị:** Đối chiếu class và che khuất trên mẫu có vật thật trước khi ước lượng phép sửa cả class. Kiểm thêm bằng mẫu QC trên bản nhãn cuối.
- **Nguồn:** audit_log.csv, fix_log.csv, lo5_fixed.json và batch_report_sau_sua.json.
