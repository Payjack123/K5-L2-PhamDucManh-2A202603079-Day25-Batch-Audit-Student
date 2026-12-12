# TK-2 · Độ cao Car ở lo6 và cảnh báo Cyclist chưa kết luận

- **Mã vai:** P1
- **Lô:** lo6
- **Mức:** E2 trên các mẫu Car đã xem: chinh; chưa gán mức cho toàn class hoặc các box chưa xem.
- **Trạng thái:** Đã sửa một phần; chờ QC và kiểm thêm Cyclist.
- **Kiểu:** L-Z / E2.
- **Bằng chứng ban đầu:** Car: 117 nền hợp lệ, residual trung vị +0,5178 m, 76,92% vượt +0,30 m. Cyclist: 56 nền hợp lệ, residual +0,5547 m.
- **Mẫu quyết định:** Car pp185/s01f43, pp336/s01f56, pp876/s05f41 có box bị nâng trên ảnh Cam01/Cam03/Cam06 và góc Side/Front. Cyclist pp487/s01f43 là người/xe có thật, được sửa riêng.
- **Phép sửa giữ lại:** dz=-0,45 m cho 118 Car và một Cyclist pp487. Chín Car bị chặn vì mất trên 25% điểm cũ khi có ít nhất 15 điểm; giữ nguyên để chờ kiểm. Không đổi x/y, kích thước, yaw hoặc class.
- **Kiểm sau:** Car pp81/s01f43 cho thấy độ cao phù hợp; Cyclist pp152/s03f57 thực ra là bụi cây và đã xóa. Cyclist pp487 được mở lại, không thấy cắt đầu/bánh rõ; không coi đây là mẫu độc lập với chính nó.
- **Hoàn tác:** 53 phép dịch thử Cyclist được trả đúng z trước thử, vì các mẫu bị lẫn bụi cây/phần bus và không đủ bằng chứng giữ sửa toàn class.
- **Kết quả đo lại:** Car residual +0,0785 m, không còn đạt ngưỡng L-Z. Cyclist còn 54 nền hợp lệ, residual +0,5475 m, vẫn có cờ. Chưa kết luận mọi Car đúng hoặc Cyclist cần hạ đồng loạt.
- **Nguồn:** audit_log.csv (10 lượt lo6), fix_log.csv, lo6_fixed.json (189 box), batch_report_sau_sua.json.
- **Đề nghị:** Kiểm riêng các ngoại lệ, box ma và nền lề đường; thực hiện QC cuối trước quyết định Release/Hold/Rework.
