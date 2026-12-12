# Báo cáo Day 25 · SOLO

Mã vai P1 · hình thức cá nhân, phụ trách cả sáu lô. Phân công và thông tin thành viên ở [TEAM.md](../../TEAM.md). Đây là bản dự thảo sau kiểm T4 đủ sáu lô và lượt xem 60 mẫu QC; còn chín kết luận QC, lịch sử ngân sách và mốc Day24 v1 chưa hoàn tất.

## 1. Mục tiêu và cách làm

Tôi dùng thống kê theo class, khoảng cách và lô để chọn mẫu có mục tiêu thay vì sửa lần lượt mọi box. Kế hoạch T2 đã push ở commit `02761ad`; các ngưỡng giữ nguyên. Tất cả kết luận dưới đây tách số đo của script, thao tác đã lưu và phần chưa được xác nhận.

## 2. Tiến độ có bằng chứng

| Chặng | Kết quả đã có | Còn thiếu |
| --- | --- | --- |
| T1 | s05f01: 19 pre-label → 10 box được giữ; công sửa 4,0 | Day 24 v1 được chỉ định và lý do trực quan chi tiết |
| T2 | Kế hoạch, giả thuyết, ngân sách 40 lượt; đã push | Đối chiếu lượt đã thực sự dùng |
| T3 | 1060 box trong 50 m; 1228 dòng cờ trên 900 box; 11 kiểm tra đạt | Xác nhận cảnh báo bằng mẫu T4 |
| T4 | Đã kiểm theo kế hoạch lo1, lo2, lo3, lo4, lo5, lo6; nhật ký mới 40 lượt, giữ các sửa có bằng chứng | Lượt cũ lo1, các mẫu chưa rõ và QC cuối |
| T5 | Báo cáo số liệu và 8 phiếu lỗi | Bằng chứng và mức lỗi cuối cho các nghi vấn |
| T6 | Đã xem 60 mẫu, chấm 51: 8 OK, 30 chinh, 13 nhe | 9 mẫu chưa rõ; phán quyết và diagnosis.json chưa chốt |

## 3. Sáu lô sau phần sửa đã lưu

| Lô | Chẩn đoán ban đầu | Phép sửa đã giữ | Đo lại | QC / quyết định |
| --- | --- | --- | --- | --- |
| lo1 | Nghi L-XY trên Cyclist | Giữ ba frame đầu sau chuẩn hóa; phần còn lại xóa 3 E6, sửa riêng y pp732 và occluded pp823 | 150 box; vẫn có ứng viên L-XY | 7/10 đã chấm; 3 chưa rõ |
| lo2 | Chưa xác nhận lỗi cả class | Sửa 1 class, 3 che khuất; xóa 0 box | 145 box; chưa có phán quyết QC | 8/9 đã chấm; 1 chưa rõ |
| lo3 | Chưa xác nhận lỗi cả class | Xóa 2 E6; giữ hình học và các trường hợp chưa rõ | 181 box; chưa có phán quyết QC | 9/10 đã chấm; 1 chưa rõ |
| lo4 | Kích thước Car nhỏ, sát ngưỡng 15% | Xóa 2 E6; không giữ thử tăng kích thước 130 box | Còn 168 box; hình học các box giữ lại không đổi | 9/11 đã chấm; 2 chưa rõ |
| lo5 | Chưa xác nhận lỗi cả class | Xóa 4 E6; bật occluded pp851; không xoay cả class | 178 box; chưa có phán quyết QC | 9/10 đã chấm; 1 chưa rõ |
| lo6 | Nghi L-Z trên Car/Cyclist | Giữ dz=-0,45 cho 118 Car và 1 Cyclist; xóa 3 E6; hoàn tác dịch cả class Cyclist | Car không còn đạt ngưỡng L-Z; Cyclist còn cảnh báo | 9/10 đã chấm; 1 chưa rõ |

## 4. Sửa và kiểm chứng

Tôi đã xác nhận có xóa box không thấy vật thật, chỉnh vị trí/kích thước và đổi class ở ba frame đầu lo1. Các thao tác đã Save được giữ trong bản xuất; lý do từng box và số lượt mở còn cần đối chiếu. Không suy ra số lượt soi từ số box đã xóa.

Bảy box có roll/pitch khác 0 được chuyển về hộp đứng bao trọn tám góc cũ để phù hợp công cụ xuất. Tâm, yaw và class giữ nguyên. Số điểm trong bảy box từ 5852 thành 5901; toàn bộ điểm cũ được giữ. Riêng lần chuẩn hóa lo1, API xác nhận chỉ bảy shape thay đổi; các shape còn lại và job 46–51 không đổi tại thời điểm đó. Sau đó lo6 được xử lý trong phiên riêng. Phép này xử lý định dạng, chưa chứng minh nhãn đúng về mặt vật lý.

Sau khi dùng các bản xuất hiện tại, còn 979 box trong 50 m, 1072 dòng cờ trên 826 box. Cảnh báo lo1 và lo6 vẫn còn. Phần lo6 chỉ giữ phép hạ cho nhóm Car đủ điều kiện và một Cyclist đã xác nhận; 53 phép hạ thử Cyclist đã được hoàn tác. Chưa quyết định Release.

## 5. Giới hạn và phần cần hoàn tất

T6 đã xem đủ 60 mẫu theo seed SOLO trên các tệp lo1–lo6_fixed.json không đổi: 51 dòng chấm được, 9 dòng chưa rõ. Trong phần đã chấm có 8 OK, 30 lỗi chinh và 13 lỗi nhe; chưa ghi lỗi nang nhưng không suy ra chín mẫu chưa rõ không có lỗi nặng. Các dòng chưa rõ giữ code/level trống, không tự tính OK. Chưa có đủ 60 kết luận hoặc phán quyết cuối; xem qc_status.md và qc_pending.md. Lượt T6 tách riêng, không cộng vào 40 lượt T4 mới đã ghi; lượt T4 cũ lo1 vẫn chưa rõ.

Mốc Day24 v1 được chỉ định và lý do/lượt mở cũ ở lo1 vẫn chưa đối chiếu xong. Làm cá nhân nên chưa có kiểm tra độc lập giữa ba người. Chưa có đáp án Coach hoặc phiên phản biện để ghi thành kết luận. Nguồn: [QC](../../ket-qua/qc.csv), [mẫu chưa rõ](../../ket-qua/qc_pending.md), [báo cáo lỗi](../../ket-qua/model_defect_report.md) và [nhật ký sửa](../../ket-qua/fix_log.csv).

## 6. Kiểm sau sửa lo6

Car pp81 là mẫu khác với các Car dùng quyết định phép hạ; độ cao sau sửa phù hợp hơn. Cyclist pp152 cũng là mẫu khác nhưng phát hiện E6 do bụi cây, nên đã xóa và thu hẹp phép sửa. Cyclist pp487 được mở lại để xem phép sửa riêng, không tính là mẫu độc lập với chính lượt trước. Bản cuối lo6 có 189 box; phần Car cải thiện residual trung vị +0,5178 → +0,0785 m. Cyclist còn cảnh báo và các ngoại lệ cần QC, chưa xem đây là lô đã đạt.


## 7. Kiểm lo4

Đã xem sáu box theo kế hoạch điều chỉnh có ghi lý do. Chỉ xóa pp777 và pp255/s02f06 vì là vùng xe mang cảm biến và đảo giao thông/cột đường; bản xuất còn 168 box. Bản thử tăng kích thước 130 Car chỉ nằm trong local/, chưa từng được đưa lên CVAT. Dù giữ toàn bộ điểm cũ và tăng điểm trong box từ 16.166 lên 38.474, các mẫu độc lập không đủ xác nhận do E6 và che khuất; vì vậy không giữ phép tăng kích thước. Chưa gán L-SIZE, chưa coi các lượt chưa rõ là OK và chưa chốt QC.

## 8. Kiểm phần còn lại lo1

Đã kiểm bảy lượt, xóa ba box cây/bụi pp676/231/658, sửa riêng tâm y của pp732 thêm 0,3718 m và đánh dấu che khuất cho pp823. Bản xuất còn 150 box; ba frame đầu của tôi được giữ nguyên trong phiên này. Không áp dụng dịch cả class và không dùng số điểm tăng để kết luận mọi box đúng. Lượt kiểm cũ chưa thể dựng lại từ các lệnh xóa trong CVAT; QC và phán quyết cuối vẫn chờ.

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

Các mục kiểm và sửa trước đó là lịch sử của từng phiên. Chưa thêm kết quả phản biện, đáp án Coach hoặc phán quyết cuối khi chưa có dữ liệu thực tế.
