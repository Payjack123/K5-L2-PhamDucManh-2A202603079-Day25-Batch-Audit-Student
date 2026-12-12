# Pre-label có tiết kiệm công không · SOLO

Frame Day 24 đã đo: `s05f01` · task 48, job 51 · bản người học đã kiểm và xác nhận giữ: `local/t1_final.csv` (10 box). Người học xác nhận chủ động giữ phiên bản hiện tại trong hội thoại; không khôi phục hay sửa thêm annotation.

Lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s05f01`.

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản người học đã kiểm | 9 | 0 | 10 | 1 | 4,0 |
| pre-label → Day 24 v1 | Chờ bản v1 được chỉ định | | | | |
| bản đã kiểm → Day 24 v1 | Chờ bản v1 được chỉ định | | | | |

Theo công thức của bài, vẽ lại 10 box cuối tốn 10 đơn vị; công sửa đo được là `0,3 × 10 + 1 × 1 + 0,5 × 0 = 4,0`, thấp hơn 60% so với vẽ lại toàn bộ. Chỉ số này không tính thời gian quan sát và không tự chứng minh nhãn cuối đúng.

Số trong bảng dùng ghép theo BEV IoU ≥ 0,5. Theo ID thực tế, người học bỏ 9 box và đổi box `pp_id=18` từ Car thành Truck, kèm đổi tâm/kích thước. Box Truck không còn ghép được với box Car cũ ở ngưỡng IoU nên công cụ tính thêm 1 lần xóa và 1 lần thêm, không tính thành một lượt sửa. Box `pp_id=6` dịch tâm 0,06866 m, dưới ngưỡng 0,3 m của công cụ nên vẫn tính giữ nguyên.

`checks.py` Day 24 đã chạy trên cả hai CSV với dữ liệu VF gốc: bản đầu 19 box có 7 dòng cảnh báo trên 5 box; bản cuối 10 box còn 1 dòng cảnh báo. Các kết quả nằm ở `local/t1_flags_pre.csv` và `local/t1_flags_final.csv`.

Một cảnh báo cụ thể: `pp_id=8` (`p9` ở CSV ban đầu) có cờ E2/R_DAY. Đây là cờ đo đáy so với nền, không tự chứng minh cần hạ box. Một việc script không tự quyết định được là đổi class của `pp_id=18` từ Car sang Truck; quyết định này do người học thực hiện trong lượt kiểm.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s05f01 | pp_id=2 / CVAT 7582 | Car | 0,9321 | Người học giữ trong bản cuối; 768 điểm trong box, đáy lệch nền ước tính +0,1997 m. |
| s05f01 | pp_id=4 / CVAT 7584 | Car | 0,8781 | Người học giữ trong bản cuối; 4.307 điểm trong box, đáy lệch nền +0,2616 m, dưới ngưỡng E2 0,3 m. |
| s05f01 | pp_id=9 / CVAT 7589 | Car | 0,6371 | Người học giữ trong bản cuối; 127 điểm trong box, đáy lệch nền +0,0477 m. |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s05f01 | pp_id=7 / p8 ban đầu | Car | 0,7229 | Đã xóa trong bản người học xác nhận. Cần người học bổ sung lý do nhìn thấy khi kiểm; không suy ra box ma chỉ từ thao tác xóa. |
| s05f01 | pp_id=8 / p9 ban đầu | Cyclist | 0,6559 | Đã xóa trong bản cuối; trước đó có cờ E2. Cần bổ sung lý do xóa thực tế, vì phép thử hạ box không bảo toàn điểm vật thể. |
| s05f01 | pp_id=10 / p11 ban đầu | Car | 0,6290 | Đã xóa trong bản người học xác nhận; lý do trực quan chưa được ghi chi tiết trong hội thoại. |

Mẫu này chỉ có một frame. Các box Car được giữ có bằng chứng điểm LiDAR nêu trên; chưa suy rộng độ tin cậy cho toàn bộ class hoặc khoảng cách khác. Các lý do trực quan cần người học ghi bằng lời của mình.

## Kết quả kiểm tra tự động đã thực hiện

Lần kiểm tự động trước khi hoàn thiện: frame `s05f01`, task `48`, job `51`, có 19 pre-label; kiểm bằng số đo 10 box có `pp_id` 0–9. Lần đo tự động chưa gồm xác nhận bằng ảnh. Sau đó P1 tự kiểm tra, lưu bản 10 box và xác nhận giữ bản này; bảng công sửa phía trên được tính từ bản đã xuất sau lượt kiểm đó.

Script xử lý 67.869 điểm LiDAR ở máy, chạy 8 quy tắc của Day 24. Chín box chưa bị các quy tắc này đánh dấu; box `pp_id=8` (Cyclist, ID CVAT `7588`) có cờ E2: đáy cao hơn nền vòng 0–4 m ước tính 0,9537 m.

Phép thử hạ box 8 xuống nền làm số điểm trong box giảm từ 66 xuống 34 (mất 48,5%). Phép thử chỉ chạy trong bộ nhớ, chưa áp dụng lên CVAT. Giữ nguyên box và chờ xác nhận bằng góc nhìn bên/camera; không coi việc hết cờ E2 là bằng chứng phép sửa tốt hơn.

Khi đối chiếu Bảng 4.3 gốc: box 0 dài 3,6115 m, cao 1,3455 m; box 1 rộng 1,6456 m, đều dưới cận tương ứng của bảng nhưng còn trong khoảng nới 15% của quy tắc Day 24. Box 5 cao 1,3998 m, chỉ thấp hơn cận 1,4 m 0,0002 m. Box 1 chưa ước tính được nền. Các trường hợp này cần xác minh, chưa kết luận là lỗi chỉ bằng ngưỡng kích thước.

Nhãn đối chiếu đang là ứng viên lọc từ `r2_L1_K2.csv` của Day 24, chứa 18 box cùng frame. Hồ sơ Day 24 ghi Hold và chưa khóa bộ v1 theo phạm vi mới, nên chưa dùng bản này để ghi hai phép so sánh chính thức với Day 24 v1. Phần kiểm thủ công và phép đo công sửa đã có; T1 còn chờ đúng bản v1 được chỉ định và các lý do trực quan chưa ghi chi tiết.

## Bản đã xuất sau khi người học xác nhận

- Tệp `local/t1_final.csv`: 10 cuboid trên đúng một frame `s05f01`, xuất từ job 51 của task 48.
- P1 xác nhận giữ bản hiện tại 10 box. Bản này được xuất và đo công sửa, không thay đổi box sau khi xác nhận.
- Các `pp_id` đã bỏ so với đầu vào: 7, 8, 10, 12, 13, 14, 15, 16, 17.
- Box `pp_id=18`: Car → Truck, tâm dịch 0,90690 m, kích thước từ 4,1696 × 1,7764 × 1,6951 m thành khoảng 5,9231 × 2,7932 × 2,9157 m.
- Bản cuối còn cờ E1/R_YAW_PCA trên Truck ID 7598. Quy tắc đo lệch trục chính điểm so với yaw, không tự xác nhận đầu–đuôi hoặc hướng thực tế. Giữ bản người học đã chọn; cần ghi giải thích từ lượt kiểm khi hoàn thiện báo cáo.
