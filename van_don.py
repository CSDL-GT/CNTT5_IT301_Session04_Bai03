SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace()."""
    if text == "":
        return ""

    first_char = text[0]
    rest_cleaned = clean(text[1:])
    if first_char in (" ", "-"):
        return rest_cleaned
    return first_char.upper() + rest_cleaned


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    if digits == "":
        return 0

    last_digit = int(digits[-1])
    if double:
        doubled = last_digit * 2
        current_value = doubled - 9 if doubled > 9 else doubled
    else:
        current_value = last_digit

    return current_value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn."""
    # Khi gắn thêm chữ số kiểm tra vào cuối (vị trí 1 từ phải sang, double=False),
    # chữ số cuối của body sẽ nằm ở vị trí 2 từ phải sang (double=True).
    partial_sum = luhn_sum(body, True)
    return (10 - (partial_sum % 10)) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    cleaned_code = clean(text)
    if len(cleaned_code) != 12 or not cleaned_code.startswith("JT") or not cleaned_code[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return cleaned_code


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    digits_part = code[2:]
    return luhn_sum(digits_part, False) % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    if not codes:
        return []

    raw_first = codes[0].strip()
    rest_invalid = invalid_codes(codes[1:])
    if raw_first == "":
        return rest_invalid

    try:
        normalized_code = normalize(raw_first)
        if not is_valid(normalized_code):
            return [raw_first] + rest_invalid
        return rest_invalid
    except ValueError:
        return [raw_first] + rest_invalid


def _has_parcel(parcels, code):
    """Hàm phụ đệ quy kiểm tra mã vận đơn đã tồn tại trong danh sách đơn chưa."""
    if not parcels:
        return False
    if parcels[0][0] == code:
        return True
    return _has_parcel(parcels[1:], code)


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    normalized_code = normalize(code_text)
    if not is_valid(normalized_code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    if _has_parcel(parcels, normalized_code):
        raise ValueError(f"Mã {normalized_code} đã được nhận")

    recipient_name = name.strip()
    if not recipient_name:
        raise ValueError("Người nhận không được để trống")

    new_parcel = [normalized_code, recipient_name]
    parcels.append(new_parcel)
    return new_parcel