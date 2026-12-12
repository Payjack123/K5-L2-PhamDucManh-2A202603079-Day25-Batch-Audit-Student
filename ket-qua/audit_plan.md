# Kế hoạch kiểm định · SOLO

Người thực hiện: P1 · Phạm Đức Mạnh · MSSV 2A202603079 · lớp K5-L2. Phân công và ID task ở [TEAM.md](../TEAM.md).

## Dữ liệu được biết trước khi kiểm định

Chỉ dùng danh sách frame, số box theo class và metadata task để lập kế hoạch. Chưa đo hoặc kết luận lỗi của 6 lô ở T2.

| Lô | Task ID | Frame | Car | Cyclist | Pedestrian | Truck | Bus | Tổng box |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| lo1 | 42 | 6 | 142 | 69 | 9 | 0 | 0 | 220 |
| lo2 | 43 | 6 | 82 | 34 | 14 | 11 | 4 | 145 |
| lo3 | 44 | 6 | 138 | 38 | 7 | 0 | 0 | 183 |
| lo4 | 45 | 6 | 135 | 30 | 5 | 0 | 0 | 170 |
| lo5 | 46 | 6 | 123 | 49 | 10 | 0 | 0 | 182 |
| lo6 | 47 | 6 | 128 | 59 | 5 | 0 | 0 | 192 |
| Tổng | | 36 | 748 | 279 | 50 | 11 | 4 | 1.092 |

Số lượng trên tính toàn bộ đầu vào, chưa lọc bán kính 50 m. Class ít box được ghi thiếu mẫu khi chạy thống kê, không suy ra chắc chắn có hoặc không có lỗi cả lô.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

Trạng thái: nội dung đã được người học kiểm và duyệt. Thực hiện cá nhân, mã vai P1; mã SOLO khớp sáu task hiện có. Mốc khóa là lần commit/push kế hoạch lên GitHub. Mọi lượt xem 6 lô đã có nhưng chưa ghi nhật ký cần được bổ sung vào ngân sách.

Kế hoạch được viết từ yêu cầu bài, số lượng box theo class và kinh nghiệm kiểm T1. Chưa dùng kết quả đo lỗi của 6 lô để chọn ngưỡng. Người học đã tự kiểm T1, xác nhận giữ bản cuối 10 box; đã xuất CSV và đo công sửa 4,0. T1 còn chờ đúng bản Day 24 v1 được chỉ định và bổ sung lý do trực quan; không ghi T1 là đã hoàn thành toàn bộ.

- H1 · Độ cao L-Z: trong một lô lo1–lo6 có thể có một class bị dịch z đồng loạt. Với ít nhất 10 box có nền hợp lệ, cảnh báo khi trung vị `đáy − ground_z` vượt 0,30 m về trị tuyệt đối, ít nhất 60% box lệch cùng dấu trên 0,30 m và trung vị lệch rõ hơn mốc các lô còn lại ít nhất 0,20 m. Bác bỏ giả thuyết lỗi riêng của lô nếu đủ mẫu nhưng không đạt các điều kiện này; thiếu mẫu thì chưa kết luận. Chênh với đáy tham chiếu trên 0,25 m chỉ là dấu hiệu phụ. Khi xem box phải đối chiếu cả điểm vật thể vì nền vòng quanh có thể thấp hơn nền thật ngay dưới vật, như ca T1.
- H2 · Kích thước L-SIZE: một class trong một lô có thể bị co/giãn cùng một cạnh. Với ít nhất 10 box, cảnh báo khi trung vị cạnh ra ngoài Bảng 4.3, ít nhất 60% box ra cùng một phía của khoảng và trung vị cạnh lệch trên 15% so với trung vị các lô đối chiếu có cùng class đủ mẫu. Bác bỏ khi đủ mẫu nhưng không có cạnh nào đạt cả ba điều kiện; không coi một box nhỏ hoặc lệch sát biên là lỗi cả lô.
- H3 · Vị trí L-XY: tâm box của một class có thể bị dịch cùng hướng. Trên ít nhất 10 box có ít nhất 15 điểm bên trong, tính vector ngang từ tâm box tới trung vị điểm trong hệ trục VF; ghi thêm thành phần dọc/ngang box theo yaw để đối chiếu. Cảnh báo nếu độ dài vector trung vị vượt 0,30 m, ít nhất 60% vector nằm trong góc 45 độ với hướng trung vị và vector trung vị khác mốc các lô đối chiếu trên 0,20 m theo khoảng cách Euclid. Bác bỏ khi đủ mẫu nhưng độ lệch không đồng hướng hoặc không vượt ngưỡng. Không cộng các vector cục bộ của xe đi ngược chiều để kết luận phép dịch chung. Chỉ số có thể bị lệch do chỉ nhìn thấy một mặt vật; cần kiểm điểm tràn ra ngoài footprint và box đối chứng trước khi kết luận.
- H4 · Hướng L-YAW: Cyclist trong một lô có thể bị quay ngược so với luồng xe gần đó. Ghép Car gần nhất trong cùng frame, khoảng cách ngang tối đa 8 m. Với ít nhất 10 cặp, cảnh báo nếu ít nhất 60% cặp lệch yaw trên 135 độ và tỷ lệ cao hơn trung vị các lô đủ mẫu ít nhất 0,30. Bác bỏ nếu đủ cặp nhưng tỷ lệ dưới ngưỡng hoặc camera cho thấy hai vật đang đi khác hướng thật. Cần ít nhất 2 lượt xác nhận camera trước khi kết luận và sửa hướng.

Mốc đối chiếu liên lô: lấy trung vị các chỉ số của những lô khác có cùng class và đủ mẫu; không gộp số box của các lô thành một mẫu lớn. Khi không có ít nhất hai lô đối chiếu đủ mẫu, ghi thiếu đối chứng và dùng bằng chứng vật lý/camera thay vì mặc định lô có lỗi.

Các điều kiện trong từng giả thuyết được xét đồng thời. Với H1, so chênh lệch có dấu giữa trung vị residual của lô và mốc liên lô; với H2, độ lệch cạnh tính bằng `abs(trung_vị_lô / mốc_liên_lô - 1)`; với H3, lấy trung vị riêng hai thành phần x/y rồi tính độ dài. Nền không hợp lệ, class ít mẫu, box ít điểm hoặc thiếu cặp hướng đều có mẫu số riêng và ghi trạng thái chưa đủ bằng chứng.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box và đáy trừ nền | Từng class, ghi n và số nền hợp lệ | Ground LiDAR, REF_BASE, các lô khác | Điều kiện H1; nền không hợp lệ được ghi thiếu |
| Trung vị l/w/h và tỷ lệ trong Bảng 4.3 | Từng class | Bảng 4.3 và các lô khác | Điều kiện H2; ghi riêng khoảng gốc và khoảng có dung sai |
| Vector lệch tâm VF và thành phần theo yaw, độ đồng hướng | Từng class, n điểm/box | Điểm trong box, điểm tràn mép, các lô khác | Điều kiện H3; n điểm dưới 15 không dùng kết luận |
| Tỷ lệ Cyclist lệch Car gần nhất trên 135 độ | Cyclist, Car trong cùng frame | Cặp trong 8 m, các lô khác, camera | Điều kiện H4; ít nhất 10 cặp và 2 lần xem camera |
| Tỷ lệ cảnh báo E1–E8 mà script thực sự có quy tắc | Từng class trong từng lô | Số box đủ điều kiện và các lô khác | Báo tử số/mẫu số; mã chưa có quy tắc ghi chưa đo |

Phạm vi tính lỗi: bán kính ngang tối đa 50 m. Số box do `check_setup.py --counts` in ra là thống kê đầu vào chưa cắt theo bán kính; số đủ điều kiện sẽ được script ghi riêng. Tất cả ngưỡng ở trên là giả thuyết kiểm định của kế hoạch, chưa phải kết quả của dữ liệu.

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 4 | 2 | 1 | 7 |
| lo3 | 0 | 4 | 2 | 1 | 7 |
| lo4 | 0 | 4 | 2 | 1 | 7 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 0 | 6 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

Cách rút box: tối đa 3 box có dấu hiệu cần xác nhận và 1 box đối chứng ngẫu nhiên mỗi lô ở vòng 2, ưu tiên các frame khác nhau và class liên quan. Nếu chưa có cảnh báo, dùng các lượt có mục tiêu để kiểm lớp/khoảng cách chưa được đại diện. Seed chọn đối chứng: `random.seed("SOLO-D25-T4")`, thứ tự đầu vào cố định theo lô, frame và vị trí box. Box đối chứng được rút trong phần chưa xem của lô; không mở lại cùng box và tính như một mẫu độc lập.

Vòng 3 dùng 2 box khác với mẫu đã dùng để quyết định phép sửa; nếu lô không sửa thì dùng 2 box đối chứng bổ sung. Bốn lượt dự phòng được chuyển giữa các lô khi cần nhưng phải ghi thay đổi kế hoạch, tổng không vượt 40.

T1 đang dùng frame Day 24 riêng nên không ghi lượt đó vào ngân sách 6 lô. Nhật ký hiện chưa có lượt mở của lo1–lo6; nếu thực tế đã mở thì phải bổ sung và trừ lại ngân sách trước khi khóa. Mỗi lần mở hoặc mở lại ghi một dòng `opened=Y`, reviewer P1. Chạy script không tốn lượt. QC T6 là mẫu riêng sau sửa, không nằm trong 40 lượt này.

## 4. Khi nào dừng, khi nào kết luận

- Mỗi cảnh báo đọc rõ n, phạm vi class, chỉ số và đối chứng. Mở tối đa 3 box có mục tiêu để xác nhận; giữ ít nhất 1 box đối chứng ngẫu nhiên trong phân bổ vòng 2. Xem góc nhìn bên cho độ cao/kích thước và camera cho class, đầu–đuôi, che khuất khi cần.
- Chỉ coi là có bằng chứng lỗi cả lô khi chỉ số đạt ngưỡng, mẫu đủ, lệch rõ so với lô khác và các box xác nhận thể hiện cùng hiện tượng. Lỗi chung của cùng model được ghi báo cáo model, không tự coi là lỗi riêng của từng lô.
- Khi chỉ số không vượt ngưỡng trên các class đủ mẫu và kiểm đối chứng không thấy cùng lỗi lặp, ghi chưa thấy bằng chứng lỗi cả lô. Class ít mẫu hoặc không có nền/điểm/cặp hướng hợp lệ vẫn được ghi thiếu bằng chứng, không suy ra chắc chắn không có lỗi.
- Trước sửa giữ bản gốc và ghi chỉ số đích. Sau sửa chạy lại cả 6 lô, xem ít nhất 2 box khác. Giữ phép sửa khi chỉ số đích cải thiện và không có bằng chứng làm vật thể bị cắt hay sinh lỗi mới. Hết cảnh báo nhưng mất nhiều điểm vật thể, như ca T1 66 xuống 34 điểm, chưa đủ để giữ phép sửa.
- Khi hết phân bổ hoặc bằng chứng mâu thuẫn, dừng mở thêm, ghi phần chưa kiểm; cân nhắc Hold theo luật README thay vì khẳng định chắc chắn. Quyết định Release/Hold/Rework áp cho tệp cuối sau sửa và QC.
- T6 rút mẫu riêng với seed SOLO: ít nhất 60 box, mỗi lô ít nhất 8 khi có đủ điều kiện, trong 50 m. Nếu lô thiếu 8 box thì kiểm hết, giữ Hold và ghi qc_shortfall theo đề.
- Làm cá nhân: P1 thực hiện ba vòng ở các thời điểm khác nhau; ghi rõ chưa có kiểm tra độc lập giữa ba người. Cách nộp và chấm cá nhân theo hướng dẫn Coach.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

Chưa có thay đổi so với nội dung kế hoạch được duyệt. Sau khi push, giữ nguyên nội dung gốc và bổ sung mỗi thay đổi theo mẫu `thay đổi hh:mm: nội dung vì lý do`, dùng giờ Asia/Saigon. Mốc khóa căn cứ thời điểm push thực tế trên GitHub.

## 6. Tự soát trước khi khóa

- Đọc lại thông tin cá nhân trong TEAM.md, mã SOLO và hình thức làm cá nhân.
- Đối chiếu nhật ký với số lượt đã thực sự mở ở 6 lô. Nếu có lượt chưa ghi, bổ sung và điều chỉnh lại các cột trong tổng 40.
- Giữ nguyên ba phần: giả thuyết/ngưỡng, cách rút mẫu và điều kiện dừng sau khi khóa; mọi thay đổi tiếp theo có giờ và lý do.
- Chạy `python -m labkit --checkpoint plan`. Mốc này kiểm cấu trúc tệp; nội dung kế hoạch cần người học đọc lại.
- Khi người học đã kiểm xong, thực hiện lần lượt `git add TEAM.md ket-qua/audit_plan.md`, commit và push. Giờ khóa là lần push thực tế được GitHub ghi nhận, theo hạn T2 trong lịch lab.


### Bổ sung phiên kiểm lo6 · thay đổi 23:59 ngày 11/12/2026 (Asia/Saigon)

Giữ nguyên giả thuyết và ngưỡng T2. Lo6 phát sinh box ma ở gương/đầu xe buýt, vùng xe gắn cảm biến và bụi cây; vì vậy điều chuyển bốn lượt dự phòng của lo1–lo4 sang lo6. Phân bổ kế hoạch mới: lo1–lo5 mỗi lô 6 lượt, lo6 10 lượt, tổng vẫn 40; lo6 có 7 lượt vòng 2 (gồm một lần mở lại bản thử) và 3 lượt vòng 3. Mẫu Cyclist pp487 ban đầu dự trữ vòng 3 đã dùng để quyết định sửa riêng; không tính nó là mẫu xác minh độc lập. Các box khác sau sửa được mở là Car pp81 và Cyclist pp152; pp152 phát hiện E6 nên phép dịch hàng loạt Cyclist được thu hẹp.

Có 10 lượt mới đã ghi thật trong audit_log.csv; các lượt người học đã dùng ở ba frame đầu lo1 vẫn chưa có số chính xác. Do đó tổng ngân sách thực tế chưa xác định, không kết luận còn 30 lượt hoặc đã tuân thủ 40 lượt. Ngưỡng bảo toàn khi thử phép hạ: box có ít nhất 15 điểm cũ và mất hơn 25% điểm cũ thì giữ nguyên để chờ kiểm; đây là điều kiện giữ phép sửa, không đổi ngưỡng chẩn đoán T2.


### Bổ sung phiên kiểm lo4 · thay đổi 00:25 ngày 12/12/2026 (Asia/Saigon)

Giữ nguyên ngưỡng H2 trên 15% và đối chứng ngẫu nhiên s03f52 pp1. Trước khi xem ảnh hai mẫu mục tiêu, thay pp416/s04f27 và pp13/s02f27 bằng pp691 và pp324 vì tọa độ hai mẫu cũ quá gần gốc cảm biến, không đại diện xe mục tiêu. Giữ pp777 để kiểm riêng vùng ego. Vòng 2 có bốn lượt, vòng 3 xem hai box khác trên bản thử local: pp255 và pp792. Bản tăng kích thước 130 box bị loại, chưa từng áp dụng CVAT; chỉ xóa hai E6 đã xác nhận. Không đổi ngưỡng để ép L-SIZE và chưa xác nhận lỗi kích thước cả class.

Đã ghi thêm sáu lượt, tổng nhật ký mới là 16; lượt cũ lo1 chưa rõ nên tổng ngân sách thực tế vẫn cần đối chiếu.


### Bổ sung phiên kiểm phần còn lại lo1 · thay đổi 09:35 ngày 12/12/2026 (Asia/Saigon)

Giữ nguyên ngưỡng T2 và ba frame đầu đã lưu. Bảy lượt mới gồm bốn mẫu theo kế hoạch, một lần mở lại bản thử riêng pp732/s04f15 và hai box khác pp658/s05f39, pp823/s03f49. Ba mẫu là cây/bụi được xóa; chỉ sửa y riêng pp732 và thuộc tính che khuất pp823. Chưa đủ bằng chứng giữ dịch toàn class Cyclist.

Điều chuyển một lượt mục tiêu Cyclist tương lai của lo2 sang lần mở lại ở lo1; lo2 giữ Bus, Truck, đối chứng ngẫu nhiên và hai mẫu kiểm bổ sung. Phân bổ các lượt mới: lo1=7, lo2=5, lo3=6, lo4=6, lo5=6, lo6=10, tổng 40. Đây là kế hoạch phần mới, chưa chứng minh tổng thực tế không vượt 40 vì các lượt cũ ở ba frame đầu lo1 chưa xác định. Nhật ký hiện có 23 lượt mới. Sự kiện CVAT ghi 68 lệnh xóa và một lần vẽ nhưng không đủ định danh lượt soi; không dùng số lệnh xóa thay số lượt mở.


### Bổ sung phiên kiểm lo2 · thay đổi 09:42 ngày 12/12/2026 (Asia/Saigon)

Lo2 dùng năm lượt: Bus shape6827, Truck shape6715, đối chứng Car shape6804 theo seed, hai mẫu khác Bus6811 và Truck6813. Mẫu Cyclist6750 được hoãn theo phân bổ đã ghi ở phiên lo1. Chỉ sửa class/che khuất ở bốn box đã thấy; không thay ngưỡng T2 hoặc suy rộng phép sửa hình học.

Đã ghi thêm 5 lượt, tổng nhật ký mới 28; lượt cũ lo1 vẫn chưa xác định, không kết luận đây là toàn bộ ngân sách thực tế. QC cuối chưa làm.


### Bổ sung phiên kiểm lo3 · thay đổi 09:46 ngày 12/12/2026 (Asia/Saigon)

Giữ đúng sáu mẫu lo3 đã chọn: pp735, pp787, pp723, đối chứng pp224 và hai mẫu khác pp802/882. Chỉ xóa hai E6 rõ; ba trường hợp chưa rõ không tự ghi OK và không dùng cờ hướng để áp dụng xoay cả class. Ngưỡng T2 giữ nguyên.

Đã ghi thêm 6 lượt, tổng nhật ký mới 34; lượt cũ lo1 vẫn chưa xác định, không kết luận đây là toàn bộ ngân sách thực tế. QC cuối chưa làm.


### Bổ sung phiên kiểm lo5 · thay đổi 09:50 ngày 12/12/2026 (Asia/Saigon)

Giữ đúng sáu mẫu lo5 theo kế hoạch: pp207, pp634, pp316, đối chứng pp851 và hai mẫu khác pp364/234. Bốn E6 được xóa; pp851 sửa che khuất; pp234 còn mơ hồ và không tự ghi OK. Hoàn tất 40 lượt mới được ghi (lo1=7, lo2=5, lo3=6, lo4=6, lo5=6, lo6=10); lượt cũ lo1 còn chưa rõ nên không khẳng định tổng thực tế bằng 40. Dừng mở thêm mẫu T4; tiếp theo rút và kiểm mẫu T6 riêng, không tính vào ngân sách soi T4.

Đã ghi thêm 6 lượt, tổng nhật ký mới 40; lượt cũ lo1 vẫn chưa xác định, không kết luận đây là toàn bộ ngân sách thực tế. QC cuối chưa làm.
