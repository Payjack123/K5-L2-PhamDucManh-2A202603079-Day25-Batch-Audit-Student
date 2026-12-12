# Báo cáo lỗi pre-label · SOLO

Mã vai: P1. Bản dự thảo theo số liệu đã lưu; các nghi vấn cả lô chưa được xác nhận bằng lượt kiểm T4/QC đầy đủ.

## 1. Tóm tắt

Tôi phụ trách sáu lô của nhóm SOLO. Bộ đầu vào có 1.092 box; trong bán kính 50 m có 1,060 box. Script tạo 1,228 dòng cảnh báo trên 900 box khác nhau, vì một box có thể mang nhiều mã. Lo1 có ứng viên L-XY trên Cyclist; lo6 có ứng viên L-Z trên Car và Cyclist. Lo4 có kích thước Car nhỏ, nhưng chưa đạt điều kiện lệch trên 15% của kế hoạch đã khóa.

Tôi đã sửa ba frame đầu lo1: s01f29, s01f59 và s03f21, gồm xóa box không có vật thật, chỉnh vị trí/kích thước và đổi class. Lý do từng box và số lượt soi đang được đối chiếu. Bản CVAT đã lưu của lo1 có 150 box trên đủ sáu frame và đã xuất sang lo1_fixed.json. Chưa kết luận rằng ba frame này hoặc toàn lô đều đúng.

Phần chuẩn hóa để xuất gồm 7 box nghiêng: giữ tâm, yaw và class, chuyển về hộp đứng bao trọn tám góc cũ. Toàn bộ 5,852 điểm LiDAR vốn ở trong bảy box được giữ; sau chuẩn hóa có 5,901 điểm trong box. Thể tích tăng tối đa 11.13%. Đây là xử lý tương thích định dạng, không thay cho xác nhận vị trí, kích thước hay class bằng quan sát.

## 2. Cảnh báo theo class × khoảng cách × lô

Mỗi ô ghi `n / E2 / E3 / E6 / E7`: số box đủ bán kính, số cờ nền, kích thước, ít điểm và lệch tâm. Các cờ này là ứng viên của script trên pre-label gốc, chưa phải lỗi quan sát đã xác nhận. Các mã có thể trùng trên cùng box.

| Lô | Class | 0–<15 m | 15–<30 m | 30–50 m |
| --- | --- | --- | --- | --- |
| lo1 | Car | 29 / 9 / 0 / 2 / 25 | 55 / 18 / 1 / 6 / 44 | 57 / 23 / 0 / 4 / 38 |
| lo1 | Cyclist | 9 / 7 / 0 / 0 / 8 | 35 / 21 / 0 / 2 / 22 | 25 / 7 / 0 / 2 / 10 |
| lo1 | Pedestrian | 1 / 0 / 0 / 0 / 1 | 3 / 2 / 1 / 1 / 0 | 5 / 3 / 0 / 1 / 0 |
| lo2 | Car | 17 / 1 / 0 / 0 / 17 | 17 / 3 / 0 / 0 / 17 | 27 / 3 / 1 / 0 / 22 |
| lo2 | Truck | 3 / 0 / 0 / 0 / 3 | 3 / 1 / 0 / 0 / 3 | 2 / 0 / 0 / 0 / 2 |
| lo2 | Bus | 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 | 2 / 0 / 1 / 0 / 2 |
| lo2 | Cyclist | 3 / 0 / 0 / 0 / 1 | 16 / 4 / 4 / 0 / 5 | 11 / 1 / 4 / 0 / 3 |
| lo2 | Pedestrian | 3 / 1 / 0 / 0 / 0 | 5 / 0 / 0 / 0 / 0 | 5 / 1 / 0 / 1 / 1 |
| lo3 | Car | 31 / 3 / 1 / 0 / 28 | 43 / 5 / 0 / 2 / 41 | 64 / 22 / 0 / 2 / 53 |
| lo3 | Cyclist | 9 / 4 / 0 / 0 / 0 | 15 / 5 / 0 / 0 / 1 | 14 / 6 / 0 / 0 / 1 |
| lo3 | Pedestrian | 0 / 0 / 0 / 0 / 0 | 3 / 1 / 0 / 0 / 0 | 4 / 1 / 1 / 0 / 0 |
| lo4 | Car | 28 / 10 / 15 / 0 / 28 | 51 / 14 / 18 / 4 / 38 | 56 / 12 / 15 / 5 / 45 |
| lo4 | Cyclist | 4 / 3 / 0 / 0 / 1 | 16 / 10 / 0 / 0 / 4 | 10 / 1 / 0 / 0 / 0 |
| lo4 | Pedestrian | 0 / 0 / 0 / 0 / 0 | 2 / 0 / 0 / 0 / 0 | 3 / 2 / 1 / 0 / 0 |
| lo5 | Car | 29 / 8 / 0 / 0 / 28 | 36 / 13 / 0 / 8 / 26 | 58 / 15 / 0 / 2 / 46 |
| lo5 | Cyclist | 4 / 3 / 0 / 0 / 1 | 24 / 9 / 0 / 0 / 2 | 21 / 6 / 0 / 0 / 0 |
| lo5 | Pedestrian | 2 / 2 / 1 / 0 / 0 | 6 / 3 / 1 / 0 / 0 | 2 / 2 / 1 / 0 / 0 |
| lo6 | Car | 32 / 29 / 0 / 1 / 28 | 51 / 32 / 0 / 3 / 46 | 45 / 30 / 0 / 4 / 36 |
| lo6 | Cyclist | 9 / 9 / 0 / 0 / 0 | 31 / 25 / 0 / 0 / 3 | 19 / 6 / 0 / 0 / 0 |
| lo6 | Pedestrian | 0 / 0 / 0 / 0 / 0 | 3 / 2 / 0 / 0 / 0 | 2 / 2 / 0 / 0 / 0 |

Tổng số dòng theo mã trên đầu vào: E1=32, E2=400, E3=66, E6=50, E7=680. E4, E5 và E8 chưa được đo tự động; không ghi tỷ lệ bằng 0 cho ba mã này.

## 3. Nghi vấn và nguyên nhân gốc

| Lô | Nghi vấn / giới hạn | Nguyên nhân gốc |
| --- | --- | --- |
| lo1 | Cyclist: 59 box đủ điểm; vector VF (+0.2311; +0.2109) m, độ dài 0.3129 m; đồng hướng 79.66% | Chưa xác định; cần tách lỗi nhãn, model và quy trình bằng mẫu |
| lo2 | Chưa vượt ngưỡng; Truck còn 8 box, Bus 2 box trong 50 m nên thiếu mẫu | Chưa xác định |
| lo3 | Chưa vượt ngưỡng; vẫn cần đối chứng | Chưa xác định |
| lo4 | 135 Car có ít nhất một cạnh ngoài Bảng 4.3; ba trung vị lệch mốc liên lô 12,34%, 14,42%, 14,81%, chưa vượt 15% | Chưa xác định; không đổi ngưỡng để ép cảnh báo |
| lo5 | Tỷ lệ ngược hướng Cyclist–Car 3/23 = 13,04%, thấp hơn ngưỡng 60% | Chưa xác định |
| lo6 | Car: 117 nền hợp lệ, residual trung vị +0.5178 m; Cyclist: 56, residual +0.5547 m | Chưa xác định; nền vòng ngoài có thể khác nền thật dưới vật |

## 4. So với Day 24

Ở mốc T1 dùng frame s05f01, pre-label có 19 box, bản đã xác nhận giữ có 10 box. Ghép theo BEV IoU ≥ 0,5 cho kết quả giữ 9, sửa 0, xóa 10, thêm 1; công sửa là 4,0 so với 10 đơn vị để vẽ lại. Theo ID thực tế có chín box bị bỏ và một box đổi Car thành Truck; box đổi class cũng đổi hình học nên bộ ghép tính thành một xóa và một thêm. Mốc Day 24 v1 được chỉ định còn chờ, vì vậy chưa hoàn thành hai phép so sánh với v1.

Các thao tác từng box ở T1 và ba frame đầu lo1 khác với giả thuyết lỗi lặp cả class trong T3. Một lỗi lẻ hoặc một cảnh báo script chưa đủ để kết luận lỗi cả lô.

## 5. Kết quả đo lại và tiến độ kiểm

Nguồn hiện tại là sáu tệp lo1–lo6_fixed.json xuất từ CVAT, tổng 1.011 box, trong đó 979 box trong 50 m. Có 1.072 dòng cảnh báo trên 826 box khác nhau; còn ứng viên L-XY lo1 và L-Z Cyclist lo6. Giảm cờ không chứng minh chất lượng tăng; không xóa/dịch thêm box để làm hết cờ.

Nhật ký T4 ghi 40 lượt mới: lo1=7, lo2=5, lo3=6, lo4=6, lo5=6, lo6=10. Lượt cũ ở ba frame đầu lo1 chưa xác định nên tổng thực tế chưa rõ. Cả sáu lô đã có mẫu T4; các mẫu chưa đủ bằng chứng được nêu rõ trong nhật ký, không tự ghi OK.

T6 đã xem đủ 60 mẫu theo seed SOLO trên các tệp lo1–lo6_fixed.json không đổi: 51 dòng chấm được, 9 dòng chưa rõ. Trong phần đã chấm có 8 OK, 30 lỗi chinh và 13 lỗi nhe; chưa ghi lỗi nang nhưng không suy ra chín mẫu chưa rõ không có lỗi nặng. Các dòng chưa rõ giữ code/level trống, không tự tính OK. Chưa có đủ 60 kết luận hoặc phán quyết cuối; xem qc_status.md và qc_pending.md. Lượt T6 tách riêng, không cộng vào 40 lượt T4 mới đã ghi; lượt T4 cũ lo1 vẫn chưa rõ.

## 6. Phương pháp và kiểm chứng

Quy tắc giữ nguyên ngưỡng kế hoạch T2 đã push ở commit 02761ad. Sáu kiểm tra point cloud mô phỏng và năm kiểm tra công cụ đều đạt. Các ca kiểm gồm phân biệt bốn lỗi cài riêng, sai lệch chung của model, thiếu mẫu, thiếu đối chứng, tách frame, đổi đúng trục KITTI/VF, sửa lô giả lập rồi đo lại và đếm đúng lượt mở.

Phép chuẩn hóa bảy box được đối chiếu với ma trận renderer CVAT thật; kiểm tám góc cũ và toàn bộ điểm trong box trước/sau. Riêng thao tác chuẩn hóa lo1, API xác nhận chỉ bảy shape đổi góc/kích thước; các shape khác và job 46–51 giữ nguyên tại thời điểm đó. Sau đó lo6 được sửa trong phiên riêng như mục 7. Bản xuất ở mốc chuẩn hóa được đối chiếu đủ 153 shape về tọa độ, kích thước và class. Cách kiểm này xác nhận xử lý hình học và định dạng, không thay cho đánh giá đúng/sai của nhãn bằng camera.

Tài liệu số liệu: batch_report.json, flags.csv, batch_report_sau_sua.json, fix_log.csv, lo1_fixed.json. Bản sao và số đo chi tiết giữ ở local/t4/, không đưa ảnh hoặc point cloud vào bài nộp.


## 7. Kết quả kiểm và sửa lo6

Đã đối chiếu Car pp185 (s01f43), pp336 (s01f56) và mẫu đối chứng pp876 (s05f41): box đều bị nâng so với thân xe/mặt đường. Phép dz=-0,45 m được giữ cho 118 Car; chín Car khác được giữ nguyên do có ít nhất 15 điểm cũ và phép thử mất trên 25% điểm cũ. Trung vị đáy trừ nền của Car từ +0,5178 m thành +0,0785 m; Car không còn đạt điều kiện L-Z. Điều này chưa chứng minh chín ngoại lệ hoặc mọi Car đều đúng.

Cyclist pp487 (s01f43) là người đi xe hai bánh có thật, đã giữ sửa riêng dz=-0,45 m và mở lại sau sửa. Mẫu kiểm sau sửa Car pp81 (s01f43) khác với mẫu quyết định cho thấy độ cao phù hợp hơn. Cyclist pp152 (s03f57), một mẫu khác, thực ra là bụi cây; sau phát hiện này, 53 phép dịch thử Cyclist được hoàn tác đúng z trước thử. Không giữ sửa hàng loạt Cyclist để làm hết cờ.

Ba E6 đã xóa: Car pp400 (s01f43, vùng xe gắn cảm biến), Cyclist pp776 (s05f41, phần gương/đầu bus), Cyclist pp152 (s03f57, bụi cây). Các trường hợp được đối chiếu ít nhất hai camera cùng dữ liệu LiDAR. Box tồn tại nhiều điểm vẫn có thể là E6 nếu các điểm thuộc bụi cây hoặc một phần xe khác.

Bản lo6_fixed.json đã lưu có 189 box: 127 Car, 57 Cyclist, 5 Pedestrian. Tổng phạm vi cuối là 119 box đổi z, ba box bị xóa; 53 thay đổi thử đã hoàn tác. Tâm x/y, kích thước, yaw, class của các box giữ lại không đổi. Cyclist vẫn đạt điều kiện cảnh báo L-Z trên 54 nền hợp lệ, residual trung vị +0,5475 m; tín hiệu có thể lẫn box ma và nền lề đường cao. Chưa đủ bằng chứng để sửa cả class hoặc chọn Release.

Các lượt có mã E2/E6/OK nằm trong audit_log.csv; OK ở lượt kiểm sau chỉ áp cho class/độ cao được xem, không phải kết quả QC toàn bộ lô. audit_report.py chỉ đếm các dòng đang có: budget_left của công cụ chỉ tính các dòng đã ghi, không bao gồm các lượt cũ còn thiếu, nên chưa phải số lượt thực tế còn lại.


## 8. Kết quả kiểm lo4 và bản thử không được giữ

Đã kiểm sáu box: pp777/s02f06, đối chứng pp1/s03f52, pp691/s04f27, pp324/s02f27 và hai mẫu khác trên bản thử pp255/s02f06, pp792/s03f52. Hai mẫu mục tiêu ban đầu gần gốc cảm biến (pp416 và pp13) được thay bằng pp691/pp324 từ số liệu trước khi xem ảnh; đối chứng giữ đúng seed ban đầu.

Đã xóa hai E6: pp777 bao vùng xe gắn cảm biến trên Cam01/Cam03; pp255 bao đảo giao thông/cột đường trên Cam05/Cam09. Xe ở pp1 và pp792 bị che nhiều; pp691/pp324 chưa đủ tách lỗi kích thước với vị trí/che khuất. Các lượt này không tự được ghi OK hoặc xác nhận E3 chỉ vì cờ script.

Bản thử trong local/ tăng l/w/h theo 1/0,85, giữ đáy, trên 130 Car ngoài vùng sát cảm biến. Mọi điểm cũ được giữ, số điểm trong box tăng 16.166 → 38.474; trung vị kích thước về gần mốc liên lô. Tuy nhiên, kiểm hai mẫu khác cho thấy pp255 là box ma, pp792 bị hàng cây che thân. Các chỉ số đẹp hơn không đủ để giữ phép sửa. Bản tăng kích thước chưa từng áp dụng CVAT; không có 130 box nào cần hoàn tác trên server.

Bản lo4_fixed.json hiện có 168 box: 133 Car, 30 Cyclist và 5 Pedestrian. Chỉ hai E6 bị xóa; toàn bộ tọa độ, góc, kích thước, class và thuộc tính của 168 box giữ lại khớp bản trước kiểm. Ngưỡng H2 trên 15% không đổi; chưa xác nhận L-SIZE cả lô và chưa chọn Release. QC cuối vẫn cần thực hiện trên phiên bản nhãn được khóa.


## 9. Kiểm phần còn lại lo1

Bảy lượt mới gồm sáu box khác nhau và một lần mở lại bản thử riêng. Đã xóa ba Cyclist E6: pp676/s05f39 (Cam05/Cam06), pp231/s03f49 (Cam08/Cam09), pp658/s05f39 (Cam07/Cam08), đều bao cây/bụi thay vì người/xe hai bánh. Đối chứng Car pp628/s04f15 có xe thật nhưng ở xa và bị che một phần; không tự ghi OK toàn box.

Cyclist pp732/s04f15 có người và xe thật. Chỉ sửa KITTI y=1,9894 → 2,3612 m, dy=+0,3718 m; x/z, kích thước, yaw và class giữ nguyên. Bản thử được mở lại: hình chiếu phù hợp hơn, điểm trong box 64 → 101, giữ 62/64 điểm cũ. Đây là sửa riêng E7, không chứng minh vector dịch của cả class. Cyclist pp823/s03f49 bị hàng rào che bánh/phần dưới xe, đã sửa E8 bằng occluded=false → true, giữ nguyên hình học. Các mẫu cây/bụi và che khuất không đủ để giữ dịch toàn class dù T3 vẫn có L-XY.

Lo1 hiện có 150 box: 118 Car, 24 Cyclist, 7 Pedestrian và 1 Truck. Đối chiếu API xác nhận ba frame đầu và tất cả shape ngoài năm shape nêu trên giữ nguyên so với đầu phiên này; các job khác cũng giữ nguyên. Việc chuẩn hóa bảy box đã xảy ra trước phiên này, không tính thành sửa mới ở ba frame đầu. Số lượt cũ vẫn chưa xác định: sự kiện CVAT có 68 lệnh xóa và một lần vẽ nhưng thiếu định danh lượt soi, không thể dùng chúng để dựng nhật ký quan sát. Chưa thực hiện QC cuối.


## Kiểm và lưu lo2

Đã xem năm mẫu theo phân bổ điều chỉnh. Đổi SUV shape6813/s04f12 từ Truck sang Car, đánh dấu che khuất cho shape6827/6715/6811; giữ mọi tọa độ, góc và kích thước. Đối chứng Car shape6804 có vật thật và footprint phù hợp trong phạm vi quan sát. Hai Bus và số Truck ít chưa đủ kết luận lỗi cả class; không giãn Bus chỉ để lọt Bảng 4.3. Các thuộc tính pp_id gốc của năm box đều trống; CVAT-xxxx chỉ là mã truy vết nội bộ, không phải pp_id gốc. Bản xuất lo2_fixed.json có 145 box.

Hiện đo trên bản xuất CVAT của lo1, lo2, lo4, lo6; các lô chưa xuất dùng prelabel.json gốc. Sau đo có 985 box trong 50 m, 1078 dòng cờ trên 831 box khác nhau. Nhật ký có 28 lượt kiểm mới (lo1=7, lo2=5, lo4=6, lo6=10); lượt cũ ba frame đầu lo1 vẫn chưa rõ. Không dùng tổng này để khẳng định đã tuân thủ ngân sách 40. Các lô/mục còn chờ: lo3, lo5; QC cuối chưa làm.

## Kiểm và lưu lo3

Đã xem sáu mẫu, xóa Pedestrian pp735/s01f33 bao trụ/thiết bị cổng và Cyclist pp882/s01f33 bao cây/bụi. pp882 chỉ có Cam05 có hình chiếu trong ảnh; không ghi thành xác nhận hai camera. Car pp723 có vật thật và footprint phù hợp; đối chứng pp224, hướng Cyclist pp787 và tình trạng người đi/xe đỗ pp802 còn chưa đủ rõ, giữ nguyên. Không thay bất kỳ hình học hoặc thuộc tính nào của 181 box còn lại, không xoay cả class từ hướng Car lân cận. Bản xuất lo3_fixed.json có 181 box.

Hiện đo trên bản xuất CVAT của lo1, lo2, lo3, lo4, lo6; các lô chưa xuất dùng prelabel.json gốc. Sau đo có 983 box trong 50 m, 1077 dòng cờ trên 830 box khác nhau. Nhật ký có 34 lượt kiểm mới (lo1=7, lo2=5, lo3=6, lo4=6, lo6=10); lượt cũ ba frame đầu lo1 vẫn chưa rõ. Không dùng tổng này để khẳng định đã tuân thủ ngân sách 40. Các lô/mục còn chờ: lo5; QC cuối chưa làm.

## Kiểm và lưu lo5

Đã xem sáu mẫu; xóa bốn E6 pp207/364 (Cyclist), pp634 (Pedestrian) và pp316 (Car), đều bao cây hoặc dải phân cách. Đối chứng Car pp851 có vật thật nhưng bị xe khác che, đã bật occluded=true. Mẫu pp234 bị hàng cây che, chưa đủ tách box ma với vật khuất/lệch tâm nên giữ nguyên. Không xoay Cyclist cả class từ hướng xe Car và không sửa độ cao của box ma. Toàn bộ hình học các box giữ lại không đổi; bản xuất còn 178 box. Bản xuất lo5_fixed.json có 178 box.

Hiện đo trên bản xuất CVAT của lo1, lo2, lo3, lo4, lo5, lo6; các lô chưa xuất dùng prelabel.json gốc. Sau đo có 979 box trong 50 m, 1072 dòng cờ trên 826 box khác nhau. Nhật ký có 40 lượt kiểm mới (lo1=7, lo2=5, lo3=6, lo4=6, lo5=6, lo6=10); lượt cũ ba frame đầu lo1 vẫn chưa rõ. Không dùng tổng này để khẳng định đã tuân thủ ngân sách 40. Các lô/mục còn chờ: không còn lô chưa có mẫu T4; còn các trường hợp chưa rõ; QC cuối chưa làm.


## Tiến độ QC T6

T6 đã xem đủ 60 mẫu theo seed SOLO trên các tệp lo1–lo6_fixed.json không đổi: 51 dòng chấm được, 9 dòng chưa rõ. Trong phần đã chấm có 8 OK, 30 lỗi chinh và 13 lỗi nhe; chưa ghi lỗi nang nhưng không suy ra chín mẫu chưa rõ không có lỗi nặng. Các dòng chưa rõ giữ code/level trống, không tự tính OK. Chưa có đủ 60 kết luận hoặc phán quyết cuối; xem qc_status.md và qc_pending.md. Lượt T6 tách riêng, không cộng vào 40 lượt T4 mới đã ghi; lượt T4 cũ lo1 vẫn chưa rõ.

Các mục phiên sửa ở trên ghi kết quả tại từng thời điểm trước QC. QC phát hiện thêm lỗi còn trong bản đóng băng; không coi những lỗi này đã được sửa hoặc xóa. Hai trường hợp gán Car lên thân Bus và Cyclist lên SUV cần đo hộp đúng vật, không thể chỉ thay class với kích thước cũ. E3 ghi theo Bảng 4.3 được nêu rõ trong từng dòng, không tự coi là phép giãn chung đã xác nhận.
