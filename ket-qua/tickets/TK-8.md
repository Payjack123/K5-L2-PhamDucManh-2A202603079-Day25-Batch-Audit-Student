# TK-8 · Lỗi còn lại phát hiện trong mẫu QC

- **Mã vai:** P1
- **Trạng thái:** Ghi nhận trên bản nhãn đóng băng, chưa sửa trong vòng QC; chín mẫu khác chưa đủ bằng chứng.
- **Phạm vi:** 60 mẫu đã xem, 51 đã chấm: 22 E6, 5 E3, 3 E4, 13 E8, 8 OK; không suy rộng phần đã chấm thành tỷ lệ của cả 1.011 box.
- **Ví dụ:** lo1 s03f49 pp406 bao cột; lo3 s01f33 pp91 bao thiết bị cổng; lo4 s03f52 pp277 và lo6 s05f41 pp311 gán Car lên thân Bus; lo5 s02f33 pp861 gán Cyclist lên SUV.
- **Tác động:** Box ma và sai class còn xuất hiện ở nhiều lô cùng model; cần xử lý từng vật và tách khỏi giả thuyết lỗi hệ thống do tọa độ/kích thước. Không dùng số điểm hoặc confidence thay quan sát.
- **Đề nghị:** Đối chiếu chín mẫu chưa rõ; các trường hợp đã thấy cần vẽ/đo lại đúng vật, xuất phiên bản mới và rút QC lại nếu sửa. Không coi đã xóa/sửa các lỗi QC trong nhãn hiện tại.
- **Nguồn:** qc.csv, qc_status.md, qc_pending.md và sáu tệp loN_fixed.json.
