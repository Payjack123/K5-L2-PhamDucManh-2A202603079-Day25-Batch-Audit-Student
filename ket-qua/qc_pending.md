# QC cần đối chiếu thêm · SOLO

Đã xem đủ 60 mẫu theo seed `SOLO`, trong đó 51 dòng có kết luận, 9 dòng dưới đây đã xem nhưng chưa đủ bằng chứng. Trong qc.csv, các dòng này để trống code/level và có ghi chú, không được tính thành OK. Chưa hoàn tất T6 hoặc đủ điều kiện khóa bài.

Các liên kết mở job; tìm frame và pp_id ghi trong bảng. Mã CVAT-xxxx chỉ dùng truy vết shape khi pp_id gốc trống. Kiểm lại chính box trên cùng phiên bản; chưa sửa nhãn trong khi mẫu QC đang khóa theo hash.

| Lô | Frame | Box / định danh | Job | Cần đối chiếu |
| --- | --- | --- | --- | --- |
| lo1 | s03f49 | p40 / 387 | [job 45](http://localhost:8080/tasks/42/jobs/45) | Đã xem Cam03/Cam01 và LiDAR; vùng mục tiêu xa bị dải cây che, ít điểm. Chưa đủ phân biệt Car khuất với box ma/lệch nền; chưa chấm OK hoặc mã lỗi. |
| lo1 | s04f15 | p3 / 732 | [job 45](http://localhost:8080/tasks/42/jobs/45) | Cam09/Cam05: người/xe thật, tâm ngang sau sửa phù hợp hơn. Đầu/đuôi và yaw chưa đủ chắc để chốt OK toàn box hoặc E1; giữ chưa kết luận. |
| lo1 | s04f15 | p23 / 158 | [job 45](http://localhost:8080/tasks/42/jobs/45) | Cam03/Cam01 thấy xe trắng thật; một mép hình chiếu có dấu hiệu lệch nhưng LiDAR chủ yếu một mặt, chưa định lượng được lệch tâm >0,3 m hoặc kích thước >15%; chưa chấm OK/E7. |
| lo2 | s05f28 | p21 / CVAT-6839 | [job 46](http://localhost:8080/tasks/43/jobs/46) | Đã xem Cam03/Cam01 và LiDAR; hộp ở vùng cây xa, không đủ phân biệt xe bị che hoàn toàn với box ma. Chưa chấm OK/E6/E8 khi chưa xác nhận được vật. |
| lo3 | s01f33 | p30 / 665 | [job 47](http://localhost:8080/tasks/44/jobs/47) | Cam09/Cam05 và LiDAR đã xem; vị trí xa, tối và bị cây che, chưa xác nhận được người hoặc box ma. Chưa chấm OK/E6. |
| lo4 | s02f27 | p13 / 836 | [job 48](http://localhost:8080/tasks/45/jobs/48) | Cam05/Cam06 và LiDAR đã xem: vị trí 42 m bị hàng rào/cảnh nền che; xe đạp tiền cảnh không nằm cùng độ sâu. Chưa đủ phân biệt box ma với vật khuất; chưa chấm E4/E6/OK. |
| lo4 | s03f52 | p25 / 50 | [job 48](http://localhost:8080/tasks/45/jobs/48) | Cam05/Cam06 có phần mui xe sau cây nhưng không khớp rõ cùng vật giữa hai góc. Chưa tách được che khuất, lệch tâm và box ma; chưa chấm OK/E3/E6. |
| lo5 | s02f33 | p2 / 166 | [job 49](http://localhost:8080/tasks/46/jobs/49) | Cam03/Cam01 và LiDAR đã xem: có Car phía trước, box hướng 126,3 độ cắt ngang làn nhưng chưa ghép chắc với đúng vật/độ sâu; không đủ tách E1 với lệch tâm hoặc box ma. Chưa chấm OK/E1. |
| lo6 | s03f57 | p8 / 937 | [job 50](http://localhost:8080/tasks/47/jobs/50) | Đã xem Cam09/Cam05 và LiDAR; vùng mục tiêu xa sau dải cây không rõ vật, còn khả năng box ma hoặc xe bị che; chưa chấm OK/E6/E8. |

Nếu có đủ bằng chứng thì điền mã/mức lỗi hoặc OK và chạy lại summary. Nếu phải sửa annotation, tạo bản xuất và rút mẫu mới ra tệp khác, kiểm lại trước khi thay qc.csv; không sửa lot_sha256 bằng tay. Không chọn Release từ gợi ý công cụ khi vẫn có dòng chưa chấm.
