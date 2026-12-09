
"""Chương trình Highlands Membership CLI."""

from tich_diem import (
    make_bills,
    money,
    total_points,
    count_big,
    largest,
    tier,
    add_bill
)


def show_menu():
    """Hiển thị menu chính."""

    print("\n===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Hiển thị lịch sử hóa đơn và điểm thành viên."""

    if len(bills) == 0:
        print("Chưa có hóa đơn nào.")
        return

    # Hiển thị từng hóa đơn
    for index, bill in enumerate(bills, start=1):
        print(f"{index}. {money(bill)}đ")

    # Tính tổng điểm và hạng thành viên
    points = total_points(bills)
    member_tier = tier(points)

    print(f"Điểm: {points} - Hạng: {member_tier}")




def handle_add_bill(bills):
    """Nhập và thêm hóa đơn mới."""

    raw_amount = input("Số tiền hóa đơn (đồng): ")

    try:
        amount = add_bill(bills, raw_amount)

        points = total_points(bills)

        print(
            f"Đã thêm hóa đơn {money(amount)}đ. "
            f"Điểm mới: {points}."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")

    return bills


def handle_count_big(bills):
    """Nhập ngưỡng và đếm hóa đơn lớn."""

    raw_threshold = input("Ngưỡng (đồng): ")

    try:
        threshold = int(raw_threshold)
    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương.")
        return

    # Ngưỡng phải lớn hơn 0
    if threshold <= 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương.")
        return

    # Đếm hóa đơn bằng đệ quy
    count = count_big(bills, threshold)

    print(
        f"Có {count} hóa đơn từ "
        f"{money(threshold)}đ trở lên."
    )


def handle_largest(bills):
    """Hiển thị hóa đơn có giá trị lớn nhất."""

    result = largest(bills)

    if result is None:
        print("Chưa có hóa đơn nào.")
    else:
        print(f"Hóa đơn lớn nhất: {money(result)}đ")


def main():
    """Hàm điều khiển chương trình chính."""

    # Tạo danh sách hóa đơn ban đầu
    bills = make_bills()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            show_history(bills)

        elif choice == "2":
            bills = handle_add_bill(bills)

        elif choice == "3":
            handle_count_big(bills)

        elif choice == "4":
            handle_largest(bills)

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập "
                "số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
