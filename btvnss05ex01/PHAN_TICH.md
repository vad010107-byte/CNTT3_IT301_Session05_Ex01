PHÂN TÍCH BÀI TẬP HIGHLANDS MEMBERSHIP CLI
1. Phân tích Input/Output
Chức năng 1: Xem lịch sử và điểm
Input: Danh sách hóa đơn hiện tại.
Output:
Danh sách hóa đơn theo thứ tự cũ đến mới.
Tổng điểm thành viên.
Hạng thành viên tương ứng.
Trường hợp đặc biệt: Danh sách rỗng thì in Chưa có hóa đơn nào.
Chức năng 2: Thêm hóa đơn
Input: Số tiền hóa đơn.
Điều kiện hợp lệ: Số nguyên từ 1.000 đến 5.000.000.
Output: Thêm hóa đơn vào cuối danh sách và thông báo điểm mới.
Trường hợp không hợp lệ: In thông báo lỗi, không thay đổi danh sách.
Chức năng 3: Đếm hóa đơn lớn
Input: Ngưỡng số tiền.
Điều kiện hợp lệ: Số nguyên dương.
Output: Số hóa đơn có giá trị lớn hơn hoặc bằng ngưỡng.
Trường hợp không hợp lệ: In thông báo lỗi.
Chức năng 4: Hóa đơn lớn nhất
Input: Danh sách hóa đơn.
Output: Giá trị hóa đơn lớn nhất.
Trường hợp danh sách rỗng: In Chưa có hóa đơn nào.
Chức năng 5: Thoát
Input: Lựa chọn 5.
Output: Cảm ơn quý khách. Hẹn gặp lại!
2. Luồng chương trình
Khởi tạo danh sách hóa đơn ban đầu.
Hiển thị menu.
Nhận lựa chọn từ người dùng.
Kiểm tra lựa chọn:
1: Hiển thị lịch sử và tính điểm.
2: Nhập và kiểm tra hóa đơn mới.
3: Nhập và kiểm tra ngưỡng, sau đó đếm hóa đơn.
4: Tìm hóa đơn lớn nhất.
5: In lời chào và kết thúc.
Khác: Thông báo lựa chọn không hợp lệ.
Quay lại menu sau mỗi thao tác nếu chưa chọn thoát.
3. Phân tích các hàm đệ quy
3.1. total_points(bills)
Trường hợp cơ sở: Danh sách rỗng trả về 0.
Bước đệ quy: Lấy điểm của phần tử đầu tiên bằng bills[0] // 10000, cộng với kết quả của total_points(bills[1:]).
Điều kiện dừng: Mỗi lần gọi, danh sách giảm một phần tử. Khi danh sách rỗng, đệ quy dừng.
3.2. count_big(bills, threshold)
Trường hợp cơ sở: Danh sách rỗng trả về 0.
Bước đệ quy:
Nếu phần tử đầu tiên lớn hơn hoặc bằng ngưỡng, cộng 1 với kết quả đệ quy.
Nếu nhỏ hơn ngưỡng, chỉ gọi đệ quy với phần còn lại.
Điều kiện dừng: Danh sách giảm một phần tử sau mỗi lần gọi.
3.3. largest(bills)
Trường hợp cơ sở:
Danh sách rỗng trả về None.
Danh sách có một phần tử trả về chính phần tử đó.
Bước đệ quy: Tìm giá trị lớn nhất trong phần còn lại, sau đó so sánh với phần tử đầu tiên.
Điều kiện dừng: Mỗi lần gọi, danh sách giảm một phần tử.
4. Chuỗi lời gọi total_points([45000, 120000, 59000])
text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21

5. Trường hợp 5.000 hóa đơn

Với 5.000 hóa đơn, các hàm đệ quy cần khoảng 5.001 lần gọi (đối với total_points và count_big).

Python có giới hạn độ sâu đệ quy mặc định, thường khoảng 1.000 lần gọi.

Vì vậy, chương trình có thể phát sinh lỗi RecursionError trước khi xử lý hết 5.000 hóa đơn.

Ngoài ra, việc sử dụng bills[1:] tạo ra danh sách mới ở mỗi lần gọi, làm tăng chi phí bộ nhớ và thời gian xử lý.

Không nên tùy tiện tăng giới hạn đệ quy vì yêu cầu bài tập là luyện tập đệ quy cơ bản.