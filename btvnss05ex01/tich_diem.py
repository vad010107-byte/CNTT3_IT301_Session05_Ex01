"""Các hàm xử lý nghiệp vụ thẻ thành viên Highlands Coffee."""

# Danh sách hóa đơn mẫu ban đầu
SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Tạo danh sách hóa đơn mới."""
    return SAMPLE_BILLS.copy()


def money(amount):
    """Định dạng tiền có dấu chấm phân cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def total_points(bills):
    """Tính tổng điểm bằng đệ quy."""

    # Trường hợp cơ sở: danh sách rỗng
    if len(bills) == 0:
        return 0

    # Bước đệ quy: tính điểm hóa đơn đầu tiên
    first_points = bills[0] // 10000

    # Cộng điểm hóa đơn đầu với điểm các hóa đơn còn lại
    return first_points + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm hóa đơn từ ngưỡng trở lên bằng đệ quy."""

    # Trường hợp cơ sở
    if len(bills) == 0:
        return 0

    # Kiểm tra hóa đơn đầu tiên
    if bills[0] >= threshold:
        return 1 + count_big(bills[1:], threshold)

    return count_big(bills[1:], threshold)


def largest(bills):
    """Tìm hóa đơn lớn nhất bằng đệ quy, không dùng max()."""

    # Trường hợp cơ sở: danh sách rỗng
    if len(bills) == 0:
        return None

    # Trường hợp cơ sở: chỉ còn một hóa đơn
    if len(bills) == 1:
        return bills[0]

    # Tìm hóa đơn lớn nhất trong phần còn lại
    remaining_largest = largest(bills[1:])

    # So sánh hóa đơn đầu tiên với kết quả đệ quy
    if bills[0] > remaining_largest:
        return bills[0]

    return remaining_largest


def tier(points):
    """Xác định hạng thành viên."""

    if points >= 200:
        return "Kim cương"
    elif points >= 100:
        return "Vàng"
    elif points >= 50:
        return "Bạc"
    else:
        return "Thành viên"



def add_bill(bills, amount):
    """Thêm hóa đơn mới nếu số tiền hợp lệ."""

    error_message = (
        "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
    )

    # Chuyển dữ liệu đầu vào thành số nguyên
    if isinstance(amount, bool):
        raise ValueError(error_message)

    try:
        # Chấp nhận chuỗi số có khoảng trắng ở hai đầu
        if isinstance(amount, str):
            amount = amount.strip()

        # Không chấp nhận số thực
        if not isinstance(amount, (str, int)):
            raise ValueError(error_message)

        amount = int(amount)

    except (ValueError, TypeError):
        raise ValueError(error_message)

    # Kiểm tra giới hạn số tiền
    if amount < 1000 or amount > 5000000:
        raise ValueError(error_message)

    # Thêm hóa đơn vào cuối danh sách
    bills.append(amount)

    return amount
