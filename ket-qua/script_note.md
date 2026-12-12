# Ghi chú script · SOLO

Mã vai P1. Quy tắc theo kế hoạch đã duyệt và push ở commit `02761ad` trước lần phân tích sáu lô. Đây là các cảnh báo tự động, chưa phải chẩn đoán đã xác nhận bằng CVAT hoặc quyết định Release/Hold/Rework.

## 1. Quy tắc và ngưỡng

Script `src/batch_checks.py` tính theo từng class trong từng lô, chỉ lấy box trong bán kính ngang tối đa 50 m. Mỗi phép so sánh dùng trung vị của ít nhất hai lô khác có cùng class đủ mẫu, loại chính lô đang xét khỏi mốc đối chiếu.

| Mã | Điều kiện cảnh báo theo kế hoạch |
| --- | --- |
| L-Z | Ít nhất 10 box có nền hợp lệ; trị tuyệt đối trung vị đáy trừ nền > 0,30 m; ít nhất 60% cùng dấu vượt 0,30 m; lệch mốc liên lô ít nhất 0,20 m |
| L-SIZE | Ít nhất 10 box/class; trung vị một cạnh ngoài Bảng 4.3; ít nhất 60% box ra cùng phía; cạnh lệch mốc liên lô trên 15% |
| L-XY | Ít nhất 10 box có ≥ 15 điểm bên trong; vector trung vị trong trục VF dài > 0,30 m; ≥ 60% vector đồng hướng trong góc 45 độ; vector khác mốc liên lô > 0,20 m |
| L-YAW | Ít nhất 10 cặp Cyclist–Car gần nhất trong cùng frame, khoảng cách ≤ 8 m; tỷ lệ lệch yaw > 135 độ ≥ 60%; cao hơn mốc liên lô ít nhất 0,30 |

Trung vị dài/rộng/cao, tỷ lệ trong bảng, số điểm, nền hợp lệ, vector cục bộ theo yaw, tỷ lệ cảnh báo và bảng theo khoảng cách đều có trong `evidence.statistics`. Mã E1/E2/E3/E6/E7 là ứng viên do quy tắc đo; E4/E5/E8 ghi chưa đo, không gán tỷ lệ 0 để suy ra đã đạt.

Class ít mẫu hoặc không đủ lô đối chiếu có trạng thái `insufficient_samples` hoặc `insufficient_peer_lots`. `L-NONE` nghĩa là chưa vượt các điều kiện cảnh báo đã đăng ký, không đồng nghĩa mọi class đều đủ bằng chứng hoặc mọi box đều đúng.

## 2. Kết quả lần chạy đầu

```powershell
python -X utf8 src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
```

Đầu vào có 1.092 box; sau lọc 50 m còn 1.060 box. Có 1.228 dòng cảnh báo trên 900 box duy nhất; một box có thể có nhiều mã. Số dòng theo mã: E1=32, E2=400, E3=66, E6=50, E7=680. Đây không phải số lỗi đã được người học xác nhận và không phải số lượt mở box.

| Lô | Box trong 50 m | Cảnh báo cả lô | Bằng chứng chính |
| --- | ---: | --- | --- |
| lo1 | 219 | L-XY, Cyclist | 59 box đủ điểm; vector trung vị VF (+0,2311; +0,2109) m, tương ứng KITTI (-0,2109; +0,2311) m; dài 0,3129 m; 79,66% đồng hướng; khác mốc liên lô 0,2989 m |
| lo2 | 114 | Chưa vượt ngưỡng | Truck còn 8 box, Bus 2 box; chỉ 3 cặp hướng Cyclist–Car nên các phần này thiếu mẫu |
| lo3 | 183 | Chưa vượt ngưỡng | Đã có thống kê và mẫu số trong báo cáo; vẫn cần box đối chứng để tránh bỏ sót |
| lo4 | 170 | Chưa vượt ngưỡng | Car có kích thước nhỏ, cần kiểm tra trường hợp sát ngưỡng ở mục 4 |
| lo5 | 182 | Chưa vượt ngưỡng | 23 cặp hướng, tỷ lệ ngược 3/23 = 13,04%; không đạt ngưỡng 60% |
| lo6 | 192 | L-Z, Car và Cyclist | Car: 117 nền hợp lệ, trung vị residual +0,5178 m, 76,92% lệch dương; Cyclist: 56 nền hợp lệ, residual +0,5547 m, 71,43% lệch dương |

## 3. Cảnh báo nhầm và giới hạn chưa xác nhận

Ở lần đo T3 ban đầu, chưa có quan sát T4 được ghi để xác nhận cảnh báo nhầm. Sau đó P1 xác nhận đã sửa ba frame đầu lo1, gồm xóa box không có vật thật, chỉnh vị trí/kích thước và đổi class. Nhật ký từng lượt và liên hệ giữa các thao tác đó với cảnh báo cả lô vẫn chờ đối chiếu; chưa gọi cảnh báo cả lô nào là đúng hoặc sai chắc chắn.

- Nền lấy từ vòng ngoài footprint có thể thấp hơn nền ngay dưới vật. Ở T1 trước khi người học kiểm, phép hạ box Cyclist 0,9537 m làm số điểm trong box giảm từ 66 xuống 34 dù hết cờ E2. Vì vậy hết cờ độ cao không đủ để giữ phép sửa.
- Trung vị điểm trong box dễ lệch về mặt vật nhìn thấy. E7 có 680 dòng, cần xác nhận bằng hình học điểm tràn mép và box đối chứng; không coi cả 680 dòng là lỗi tâm thật.
- Cyclist và Car gần nhau có thể đang đi khác hướng thật. L-YAW cần ít nhất hai lần xem camera theo kế hoạch.
- Điểm thưa không tự chứng minh là box ma. Class, vật bị bỏ sót và đánh dấu che khuất vẫn cần lượt kiểm riêng.

## 4. Điểm có thể bỏ sót và cách bù bằng lượt mở box

Lo4 có 135 Car, trung vị dài × rộng × cao là 3,5398 × 1,4863 × 1,2741 m. Cả 135 box đều có ít nhất một cạnh ngoài Bảng 4.3; tỷ lệ thấp hơn cận lần lượt 79,26%, 100% và 93,33%. Tuy nhiên, độ lệch tương đối của ba trung vị so với mốc liên lô lần lượt chỉ 12,34%, 14,42% và 14,81%, chưa vượt ngưỡng **trên 15%** đã khóa. Script vì vậy không phát L-SIZE.

Đây là trường hợp ưu tiên kiểm tra ở lo4 bằng các lượt có mục tiêu trong ngân sách đã có, chưa phải kết luận lo4 bị cài lỗi. Không đổi ngưỡng gốc sau khi nhìn kết quả để ép cảnh báo; nếu có thay đổi cách kiểm sau khóa phải ghi giờ và lý do trong kế hoạch.

Các class nhỏ và lô ít cặp hướng cần ghi thiếu bằng chứng. Mẫu CVAT được chọn theo ngân sách T4, có box đối chứng và ít nhất hai box khác khi xác minh sau sửa. Script chưa tự sửa hoặc mở box nào; `audit_log.csv` chưa có lượt mở được ghi.

## 5. Kiểm tra code

Đã đạt 6 kiểm tra mới bằng point cloud mô phỏng: tách đúng bốn kiểu lỗi cài riêng; không nhầm sai lệch chung của model thành lỗi riêng của lô; thiếu 10 cặp thì ghi thiếu mẫu; thiếu lô đối chiếu thì chưa kết luận; láng giềng không lấy từ frame khác; đổi đúng vector ngang từ trục KITTI của dữ liệu sang VF.

Năm kiểm tra công cụ có sẵn trong `tests/test_tools.py` cũng đạt, gồm phát hiện lô bị nâng, sửa rồi hết cờ, lấy mẫu QC theo seed, checkpoint và đếm ngân sách. Trên Windows chạy test với `PYTHONUTF8=1` để tiến trình con in tiếng Việt đúng mã hóa.

```powershell
$env:PYTHONUTF8 = '1'
python -m unittest discover -s tests -p test_batch_plan_rules.py -v
python -m unittest discover -s tests -p test_tools.py -v
```

## 6. Hệ trục của gói Day 25

BIN và cuboid trong sáu task dùng trục KITTI: x trước, y trái, z lên. Đổi vector về VF theo `(x_VF, y_VF) = (y_KITTI, -x_KITTI)`. Bản báo cáo đã sửa tên hệ trục cho đúng: `median_vector_kitti` giữ vector gốc; `median_vector_vf` và `peer_vector_vf` là vector đã đổi trục. Độ dài, tỷ lệ đồng hướng và kết quả cảnh báo giữ nguyên; không đổi ngưỡng kế hoạch T2. Đây là vector giữa điểm trong box và tâm box, chưa phải tham số dịch được phép áp dụng khi chưa xác nhận T4.

## 7. Cập nhật bản đã lưu ở T4

Lo1 đã được xuất từ job 45 sang `lo1_fixed.json`: 153 cuboid trên đủ sáu frame, trong đó 152 box trong bán kính 50 m. Bảy box có roll/pitch nhỏ được chuyển sang hộp đứng bao trọn tám góc cũ, giữ tâm/yaw/class; toàn bộ 5.852 điểm vốn trong bảy box được giữ lại, số điểm trong box sau chuẩn hóa là 5.901. Thể tích tăng tối đa 11,13%. Phép sửa này nhằm tương thích công cụ xuất, chưa xác nhận nhãn đúng về mặt vật lý; phần kiểm trực quan sau sửa còn chờ và đã ghi rõ trong `fix_log.csv`.

Lần đo sau chuẩn hóa lo1, trước phiên kiểm lo6: `python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json` cho 993 box trong 50 m, 1.146 dòng cờ trên 845 box; có L-XY ở lo1 và L-Z ở lo6. Tại thời điểm đó, lo2–lo6 dùng pre-label gốc. Đây là số đo lịch sử; kết quả mới sau xử lý lo6 nằm ở mục 8.

## 8. Kiểm thực tế và phạm vi sửa giữ lại ở lo6

Phiên kiểm ủy quyền có 10 lượt mở ở tám box khác nhau, gồm hai lượt mở lại. Các ảnh camera được đối chiếu với góc nhìn LiDAR của đúng box, dùng calibration của đúng frame. Nhật ký mới nằm trong `audit_log.csv`; chưa gộp hoặc dựng lại các lượt cũ chưa rõ số lượng của ba frame đầu lo1. Công cụ báo còn 30 theo số dòng mới, nhưng chưa thể suy ra đó là số lượt thực tế còn lại.

Car pp185/s01f43, pp336/s01f56 và đối chứng pp876/s05f41 cho cùng hiện tượng box bị nâng. Đã giữ dz=-0,45 m cho 118 Car; chín Car khác giữ nguyên vì phép thử mất trên 25% điểm cũ khi có ít nhất 15 điểm. Sau xóa một box ma ở vùng xe mang cảm biến, Car còn 127 box, residual trung vị từ +0,5178 m thành +0,0785 m; Car không còn đạt ngưỡng L-Z. Mẫu Car pp81/s01f43 được xem sau sửa, khác các Car dùng quyết định phép hạ, cho thấy độ cao phù hợp hơn.

Cyclist pp487/s01f43 có người/xe hai bánh thật và được giữ sửa riêng dz=-0,45 m. Kiểm sau cho thấy pp152/s03f57 là bụi cây. Vì các mẫu Cyclist bị lẫn box ma và chưa đủ bằng chứng giữ phép hạ cả class, đã hoàn tác 53 thay đổi thử, trả đúng z trước thử. Ba E6 được xóa là Car pp400/s01f43 (vùng xe mang cảm biến), Cyclist pp776/s05f41 (phần gương/đầu bus) và Cyclist pp152/s03f57 (bụi cây).

Bản cuối `lo6_fixed.json` xuất từ job 50 có 189 box: 127 Car, 57 Cyclist và 5 Pedestrian. Phạm vi giữ lại: 119 box đổi z, ba box xóa; các x/y, kích thước, yaw, class của box giữ lại không đổi. API xác nhận toàn bộ các job khác không đổi trong phiên lo6. Bản xuất khớp toàn bộ 189 shape đã lưu. Kiểm trình duyệt thật đạt đủ 6/6 frame, mỗi frame đủ 7 camera, không có lỗi script bổ sung và không thay đổi annotation trong lúc kiểm.

Lần đo trước phiên lo4, với lo1/lo6 đã xuất: 990 box trong 50 m, 1.090 dòng cờ trên 836 box. Lo1 còn L-XY; lo6 còn L-Z trên Cyclist: 54 nền hợp lệ, residual trung vị +0,5475 m. Tại thời điểm đó lo2–lo5 dùng pre-label gốc. Các số giảm không tự chứng minh lô đạt, vì có xóa box và chỉ giữ một phần phép sửa.

## 9. Kiểm lo4 và loại bản thử tăng kích thước

Đã ghi thêm sáu lượt kiểm: pp777/s02f06, đối chứng pp1/s03f52, pp691/s04f27, pp324/s02f27 và hai mẫu khác trên bản thử pp255/s02f06, pp792/s03f52. Hai mẫu mục tiêu ban đầu gần gốc cảm biến được thay bằng xe ngoài vùng ego từ dữ liệu số trước khi xem ảnh; đối chứng ngẫu nhiên giữ nguyên.

Đã xóa hai E6: pp777 bao vùng xe mang cảm biến trên Cam01/Cam03; pp255 bao đảo giao thông/cột đường trên Cam05/Cam09. Các mẫu khác còn che khuất hoặc chưa tách được kích thước với vị trí, nên không gán OK/E3 khi chưa đủ bằng chứng. Bản lo4_fixed.json xuất từ job 48 có 168 box (133 Car, 30 Cyclist, 5 Pedestrian); chỉ hai shape bị xóa, hình học và thuộc tính của toàn bộ box giữ lại không đổi.

Bản thử chỉ trong local/ tăng l/w/h 1/0,85, giữ đáy, trên 130 Car ngoài vùng sát cảm biến. Bản thử giữ toàn bộ điểm cũ và tăng điểm trong box 16.166 → 38.474, nhưng hai mẫu kiểm khác cho thấy E6 và che khuất, không đủ xác nhận phép sửa chung. Chưa từng áp dụng tăng kích thước lên CVAT. Ngưỡng H2 trên 15% giữ nguyên; chưa xác nhận L-SIZE.

Sau lo4, các tệp cuối đang dùng là lo1_fixed.json, lo4_fixed.json và lo6_fixed.json; lo2/lo3/lo5 vẫn dùng pre-label gốc. Báo cáo sau sửa có 988 box trong 50 m, 1.085 dòng cờ trên 834 box. Vẫn còn L-XY ở lo1 và L-Z ở Cyclist lo6. Nhật ký mới có 16 lượt (lo4=6, lo6=10), chưa gồm lượt cũ lo1 chưa rõ; không suy ra ngân sách thực tế còn 24. QC và quyết định cuối chưa hoàn tất.


## 10. Kiểm phần còn lại lo1

Bảy lượt thực tế mới (sáu box, một lần mở lại) đã ghi trong audit_log.csv. Xóa ba Cyclist bao cây/bụi pp676/231/658; riêng pp732/s04f15 sửa KITTI y thêm 0,3718 m, số điểm trong box 64 → 101, giữ 62/64 điểm cũ. pp823/s03f49 sửa occluded=true vì hàng rào che phần dưới. Không đổi yaw hoặc dịch toàn class từ vector trung vị. Ba frame đầu và các job khác giữ nguyên trong phiên này; bản lo1 xuất khớp 150 shape đã lưu.

Đo lại sau lo1: 985 box trong 50 m; 1078 dòng cờ trên 831 box, còn ứng viên lo1 L-XY và lo6 L-Z. Các số 988/1085 ở phần lo4 phía trên là mốc trước phiên lo1. Tổng nhật ký mới 23 lượt; lượt cũ chưa rõ, không khẳng định còn 17 lượt hoặc đã tuân thủ ngân sách 40. Sự kiện CVAT không đủ dựng lại số lượt soi. QC cuối chưa thực hiện.


## Kiểm và lưu lo2

Đã xem năm mẫu theo phân bổ điều chỉnh. Đổi SUV shape6813/s04f12 từ Truck sang Car, đánh dấu che khuất cho shape6827/6715/6811; giữ mọi tọa độ, góc và kích thước. Đối chứng Car shape6804 có vật thật và footprint phù hợp trong phạm vi quan sát. Hai Bus và số Truck ít chưa đủ kết luận lỗi cả class; không giãn Bus chỉ để lọt Bảng 4.3. Các thuộc tính pp_id gốc của năm box đều trống; CVAT-xxxx chỉ là mã truy vết nội bộ, không phải pp_id gốc.

Hiện đo trên bản xuất CVAT của lo1, lo2, lo4, lo6; các lô chưa xuất dùng prelabel.json gốc. Sau đo có 985 box trong 50 m, 1078 dòng cờ trên 831 box khác nhau. Nhật ký có 28 lượt kiểm mới (lo1=7, lo2=5, lo4=6, lo6=10); lượt cũ ba frame đầu lo1 vẫn chưa rõ. Không dùng tổng này để khẳng định đã tuân thủ ngân sách 40. Các lô/mục còn chờ: lo3, lo5; QC cuối chưa làm.


## Kiểm và lưu lo3

Đã xem sáu mẫu, xóa Pedestrian pp735/s01f33 bao trụ/thiết bị cổng và Cyclist pp882/s01f33 bao cây/bụi. pp882 chỉ có Cam05 có hình chiếu trong ảnh; không ghi thành xác nhận hai camera. Car pp723 có vật thật và footprint phù hợp; đối chứng pp224, hướng Cyclist pp787 và tình trạng người đi/xe đỗ pp802 còn chưa đủ rõ, giữ nguyên. Không thay bất kỳ hình học hoặc thuộc tính nào của 181 box còn lại, không xoay cả class từ hướng Car lân cận.

Hiện đo trên bản xuất CVAT của lo1, lo2, lo3, lo4, lo6; các lô chưa xuất dùng prelabel.json gốc. Sau đo có 983 box trong 50 m, 1077 dòng cờ trên 830 box khác nhau. Nhật ký có 34 lượt kiểm mới (lo1=7, lo2=5, lo3=6, lo4=6, lo6=10); lượt cũ ba frame đầu lo1 vẫn chưa rõ. Không dùng tổng này để khẳng định đã tuân thủ ngân sách 40. Các lô/mục còn chờ: lo5; QC cuối chưa làm.


## Kiểm và lưu lo5

Đã xem sáu mẫu; xóa bốn E6 pp207/364 (Cyclist), pp634 (Pedestrian) và pp316 (Car), đều bao cây hoặc dải phân cách. Đối chứng Car pp851 có vật thật nhưng bị xe khác che, đã bật occluded=true. Mẫu pp234 bị hàng cây che, chưa đủ tách box ma với vật khuất/lệch tâm nên giữ nguyên. Không xoay Cyclist cả class từ hướng xe Car và không sửa độ cao của box ma. Toàn bộ hình học các box giữ lại không đổi; bản xuất còn 178 box.

Hiện đo trên bản xuất CVAT của lo1, lo2, lo3, lo4, lo5, lo6; các lô chưa xuất dùng prelabel.json gốc. Sau đo có 979 box trong 50 m, 1072 dòng cờ trên 826 box khác nhau. Nhật ký có 40 lượt kiểm mới (lo1=7, lo2=5, lo3=6, lo4=6, lo5=6, lo6=10); lượt cũ ba frame đầu lo1 vẫn chưa rõ. Không dùng tổng này để khẳng định đã tuân thủ ngân sách 40. Các lô/mục còn chờ: không còn lô chưa có mẫu T4; còn các trường hợp chưa rõ; QC cuối chưa làm.


## Tiến độ QC T6

T6 đã xem đủ 60 mẫu theo seed SOLO trên các tệp lo1–lo6_fixed.json không đổi: 51 dòng chấm được, 9 dòng chưa rõ. Trong phần đã chấm có 8 OK, 30 lỗi chinh và 13 lỗi nhe; chưa ghi lỗi nang nhưng không suy ra chín mẫu chưa rõ không có lỗi nặng. Các dòng chưa rõ giữ code/level trống, không tự tính OK. Chưa có đủ 60 kết luận hoặc phán quyết cuối; xem qc_status.md và qc_pending.md. Lượt T6 tách riêng, không cộng vào 40 lượt T4 mới đã ghi; lượt T4 cũ lo1 vẫn chưa rõ.

Mẫu rút lại bằng cùng seed và cùng nguồn khớp đủ 60 định danh/hash. qc_sample.py summary chỉ tính 51 dòng có mã hợp lệ và bỏ chín dòng chưa chấm. Không dùng điều đó để báo đủ 60 QC hoặc khóa bài.
