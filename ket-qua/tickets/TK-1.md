# TK-1 · Cyclist lo1: một lệch tâm được sửa, chưa xác nhận dịch cả class

- **Mã vai:** P1
- **Lô:** lo1
- **Kiểu:** E7 riêng pp732; E8 riêng pp823; L-XY còn là nghi vấn.
- **Mức:** chinh cho E7; nhe cho E8; chưa chốt mức lỗi cả lô.
- **Trạng thái:** Đã sửa hai trường hợp riêng, chưa có phản hồi Coach hoặc QC cuối.
- **Số liệu đầu vào:** 59 box đủ điểm; vector trung vị VF (+0,2311; +0,2109) m, dài 0,3129 m; 79,66% đồng hướng, khác mốc liên lô 0,2989 m. Cờ thống kê không phải 59 lỗi đã xác nhận.
- **Mẫu thực tế:** pp676/231/658 là cây/bụi (E6, TK-4); pp732/s04f15 có người/xe thật, tâm ngang lệch; pp823/s03f49 có người đi xe sau hàng rào. Car pp628/s04f15 là đối chứng theo seed, chưa xác nhận đủ mọi mặt hộp.
- **Đã sửa:** Chỉ pp732 có dy_KITTI=+0,3718 m, y=1,9894 → 2,3612 m. Giữ x/z/lwh/yaw/class. Mở lại bản thử thấy khớp hơn; điểm trong box 64 → 101, giữ 62/64 điểm cũ. pp823 đổi occluded=false → true vì hàng rào che bánh/phần dưới, hình học giữ nguyên.
- **Kết quả:** lo1_fixed.json hiện 150 box; ba frame đầu giữ nguyên trong phiên kiểm phần còn lại. Chưa áp dụng dịch toàn class; các mẫu cây/bụi và bề mặt bị che làm trung vị điểm có thể sai lệch.
- **Đề nghị:** Kiểm vật thật và điểm tràn trên mẫu đủ rõ trước khi suy ra phép dịch cả class; không dịch để làm hết cờ. Nguyên nhân gốc của nghi vấn cả lô chưa xác định.
- **Nguồn:** Bảy dòng LO1-REMAINING-DELEGATED-REVIEW trong audit_log.csv, fix_log.csv, lo1_fixed.json và batch_report_sau_sua.json.
