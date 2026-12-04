"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import clean, make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    sub_choice = input("Chọn: ").strip()

    if sub_choice == "1":
        raw_code = input("Mã vận đơn: ")
        try:
            code = normalize(raw_code)
            if is_valid(code):
                print(f"Mã {code} hợp lệ.")
            else:
                print(f"Mã {code} sai chữ số kiểm tra.")
        except ValueError as err:
            print(f"Lỗi: {err}")
    elif sub_choice == "2":
        raw_body = input("Lỗi: Cần đúng 9 chữ số")
        cleaned_body = clean(raw_body)
        if len(cleaned_body) == 9 and cleaned_body.isdigit():
            digit = check_digit(cleaned_body)
            print(f"Mã đầy đủ: JT{cleaned_body}{digit}")
        else:
            print("Lỗi: Mã vận đơn phải gồm JT và 10 chữ số")
    else:
        print("Lựa chọn không hợp lệ.")


def _receive_parcel(parcels):
    """Chức năng 2: nhận đơn mới và in thông báo kết quả hoặc lỗi."""
    raw_code = input("Mã vận đơn: ")
    recipient = input("Người nhận: ")
    try:
        parcel = receive(parcels, raw_code, recipient)
        print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def _check_batch():
    """Chức năng 3: kiểm tra lô mã của đối tác cách nhau bởi dấu phẩy."""
    raw_batch = input("Nhập các mã cách nhau bởi dấu phẩy: ")
    if raw_batch.strip() == "":
        codes = []
    else:
        codes = [item.strip() for item in raw_batch.split(",") if item.strip() != ""]

    bad_codes = invalid_codes(codes)
    valid_count = len(codes) - len(bad_codes)
    print(f"Hợp lệ {valid_count}/{len(codes)} mã.")
    if bad_codes:
        print(f"Mã sai: {', '.join(bad_codes)}")


def _view_parcels(parcels):
    """Chức năng 4: hiển thị danh sách đơn đã nhận."""
    if not parcels:
        print("Chưa có đơn nào được nhận.")
        return

    for idx, parcel in enumerate(parcels, start=1):
        print(f"{idx}. {parcel[0]} | {parcel[1]}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            check_menu()
        elif choice == "2":
            _receive_parcel(parcels)
        elif choice == "3":
            _check_batch()
        elif choice == "4":
            _view_parcels(parcels)
        elif choice == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()