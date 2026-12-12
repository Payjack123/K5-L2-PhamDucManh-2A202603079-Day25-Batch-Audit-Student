# Quyết định cho sáu lô · SOLO

Mã vai P1. Bản dự thảo sau lượt xem T6, chưa chốt phán quyết và chưa tạo diagnosis.json hoặc tag khóa bài. Seed `SOLO`: 60 mẫu đúng phiên bản, 51 đã chấm, 9 chưa đủ bằng chứng. Các mẫu chưa rõ không được tính là OK.

Lệnh rút: `python scripts/qc_sample.py draw data --group SOLO --fixed ket-qua --out local/t4/qc_draw_frozen.csv`. Lệnh tổng hợp: `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua`. Công cụ hiện bỏ qua 9 dòng chưa có code, vì vậy gợi ý của nó chỉ áp cho 51 dòng đã chấm.

| Lô | Mẫu đã xem | Đã chấm / chưa rõ | chinh / nang đã ghi | Gợi ý công cụ trên phần đã chấm | Quyết định cuối |
| --- | --- | --- | --- | --- | --- |
| lo1 | 10 | 7 / 3 | 3 / 0 | Hold | Chưa quyết định |
| lo2 | 9 | 8 / 1 | 2 / 0 | Release | Chưa quyết định |
| lo3 | 10 | 9 / 1 | 5 / 0 | Rework | Chưa quyết định |
| lo4 | 11 | 9 / 2 | 9 / 0 | Rework | Chưa quyết định |
| lo5 | 10 | 9 / 1 | 6 / 0 | Rework | Chưa quyết định |
| lo6 | 10 | 9 / 1 | 5 / 0 | Rework | Chưa quyết định |

Các số lỗi trên chỉ đếm lỗi đã xác nhận và ghi, chưa bao gồm chín mẫu chưa rõ; không kết luận các mẫu đó không có lỗi nặng. Chưa áp dụng gợi ý Release/Rework làm phán quyết. Lỗi E6 xuất hiện ở nhiều lô cùng model nên cần tách lỗi model chung với lỗi riêng cả class; không coi cứ nhiều box ma là một phép dịch/xoay chung. Còn ứng viên L-XY lo1 và L-Z Cyclist lo6; kích thước lo4 vẫn chưa được xác nhận thành phép sửa chung theo T2.

Nguyên nhân gốc của từng nghi vấn cả lô chưa chốt. Hold/Rework cuối cần nguyên nhân thuộc nhãn/model/cảm biến/quy trình có bằng chứng; chưa điền giá trị để đủ cấu trúc. Cần hoàn tất chín dòng trong [qc_pending.md](qc_pending.md) và tổng hợp lại trước khi khóa bài. Phần lịch sử T1 Day24 v1 và lượt soi cũ lo1 cũng còn cần đối chiếu.
