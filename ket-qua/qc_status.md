# Tiến độ QC T6 · SOLO

Trạng thái: **đã xem đủ mẫu, chưa chấm xong, chưa khóa bài**. Seed `SOLO`. Mẫu: 60; đã xem: 60; đã chấm: 51; chưa rõ: 9. Phần đã chấm: 8 OK, 30 lỗi chinh, 13 lỗi nhe; chưa có mã nang được ghi. Không suy ra các dòng chưa chấm không có lỗi.

| Lô | Đã xem | Đã chấm | Chưa rõ | Mã đã ghi |
| --- | --- | --- | --- | --- |
| lo1 | 10 | 7 | 3 | E6=3, E8=2, OK=2 |
| lo2 | 9 | 8 | 1 | E3=1, E6=1, E8=4, OK=2 |
| lo3 | 10 | 9 | 1 | E6=5, E8=2, OK=2 |
| lo4 | 11 | 9 | 2 | E3=2, E4=1, E6=6 |
| lo5 | 10 | 9 | 1 | E3=2, E4=1, E6=3, E8=2, OK=1 |
| lo6 | 10 | 9 | 1 | E4=1, E6=4, E8=3, OK=1 |

QC thực hiện theo quy trình ủy quyền, mã vai P1; mỗi dòng có ghi chú nguồn. Chín dòng chưa rõ giữ code/level trống, được công cụ bỏ qua khi tổng hợp. Không phải 60 kết luận hợp lệ và chưa đủ điều kiện lock. Không sửa annotation trong vòng QC; sáu tệp nhãn giữ đúng phiên bản/hash ở qc.csv.

Nhật ký T4 có 40 lượt mới; lượt T4 trước đó của ba frame đầu lo1 chưa rõ. Lượt T6 không cộng vào ngân sách T4. Xem [các mẫu chưa rõ](qc_pending.md), [kết quả QC](qc.csv) và [quyết định dự thảo](decision.md).

Đối chiếu lại API sau lượt xem: sáu bản xuất khớp đủ 1.011 shape đang lưu; các hash mẫu không đổi; T1 vẫn giữ nguyên 10 box.
