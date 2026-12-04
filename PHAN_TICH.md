# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1.1. Kiểm tra một mã** | `code_text`: `str` (mã vận đơn người dùng gõ tay) | `Mã <MÃ_CHUẨN> hợp lệ.` | - Bẫy 1 (`"jt 8402-1937-52"`): làm sạch thành `"JT8402193752"` và in `Mã JT8402193752 hợp lệ.`<br>- Bẫy 2 (sai dạng: thiếu/thừa số, không bắt đầu bằng `JT`, chứa chữ ở phần số, hoặc chuỗi rỗng): `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>- Bẫy 2 (đúng dạng nhưng sai số cuối): `Mã <MÃ_CHUẨN> sai chữ số kiểm tra.` |
| **1.2. Tính chữ số kiểm tra** | `body`: `str` (9 chữ số đầu của mã) | `Mã đầy đủ: JT<9_CHỮ_SỐ><CHECK_DIGIT>` | - Bẫy 1 (có dấu cách/gạch ngang): làm sạch trước khi kiểm tra độ dài 9 chữ số.<br>- Bẫy 2 (`body` không phải đúng 9 chữ số): báo lỗi định dạng 9 chữ số và quay lại menu chính, không làm sập chương trình. |
| **2. Nhận đơn** | `code_text`: `str` (mã vận đơn), `name`: `str` (tên người nhận) | Thêm `[<MÃ_CHUẨN>, <TÊN>]` vào cuối danh sách `parcels` và in thông báo nhận thành công | - Bẫy 2 (sai dạng): `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>- Bẫy 2 (sai chữ số kiểm tra): `Lỗi: Mã vận đơn sai chữ số kiểm tra`<br>- Bẫy 4 (mã đã tồn tại trong `parcels`): `Lỗi: Mã <MÃ_CHUẨN> đã được nhận`<br>- Bẫy 4 (`name` rỗng hoặc toàn dấu cách): `Lỗi: Người nhận không được để trống` |
| **3. Kiểm tra lô mã của đối tác** | `raw_batch`: `str` (chuỗi các mã phân cách bởi dấu phẩy `,`) | `Hợp lệ <a>/<n> mã.` và `Mã sai: <mã_1>, <mã_2>, ...` (giữ đúng thứ tự nhập) | - Bẫy 3 (lô rỗng `""` hoặc toàn dấu cách): `Hợp lệ 0/0 mã.` (không in dòng `Mã sai:`)<br>- Bẫy 3 (lô không có mã nào sai): chỉ in `Hợp lệ <n>/<n> mã.`, **không** in dòng `Mã sai:` |
| **4. Xem đơn đã nhận** | Không cần nhập thêm (đọc danh sách `parcels`) | In danh sách từng đơn gồm mã vận đơn và tên người nhận | - Nếu danh sách rỗng: thông báo chưa có đơn nào. |
| **5. Thoát & Điều hướng menu** | `choice`: `str` (`"1"`..`"5"` ở menu chính; `"1"`..`"2"` ở menu phụ) | Thoát vòng lặp chương trình khi chọn `"5"` | - Bẫy 5 (nhập sai ở menu phụ): `Lựa chọn không hợp lệ.`<br>- Bẫy 5 (nhập sai ở menu chính): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

---

## 2. Luồng chương trình

```text
BẮT ĐẦU
  parcels <- make_parcels()
  LẶP VÔ HẠN:
    In menu chính (1..5)
    choice <- nhập lựa chọn từ người dùng (strip)

    NẾU choice == "1":
      In menu phụ: "1. Kiểm tra một mã  2. Tính chữ số kiểm tra"
      sub_choice <- nhập lựa chọn (strip)
      NẾU sub_choice == "1":
        raw_code <- nhập mã vận đơn
        THỬ:
          code <- normalize(raw_code)
          NẾU is_valid(code) THÌ in "Mã <code > hợp lệ."
          NGƯỢC LẠI in "Mã <code > sai chữ số kiểm tra."
        BẮT ValueError e:
          in "Lỗi: <e>"
      NGƯỢC LẠI NẾU sub_choice == "2":
        raw_body <- nhập 9 chữ số đầu
        cleaned_body <- clean(raw_body)
        NẾU len(cleaned_body) == 9 VÀ cleaned_body.isdigit():
          digit <- check_digit(cleaned_body)
          in "Mã đầy đủ: JT<cleaned_body><digit>"
        NGƯỢC LẠI:
          in "Lỗi: Cần nhập đúng 9 chữ số đầu."
      NGƯỢC LẠI:
        in "Lựa chọn không hợp lệ."

    NGƯỢC LẠI NẾU choice == "2":
      raw_code <- nhập mã vận đơn
      name <- nhập người nhận
      THỬ:
        parcel <- receive(parcels, raw_code, name)
        in "Đã nhận đơn <parcel[0]> cho <parcel[1]>."
      BẮT ValueError e:
        in "Lỗi: <e>"

    NGƯỢC LẠI NẾU choice == "3":
      raw_batch <- nhập danh sách mã cách nhau bởi dấu phẩy
      codes <- tách raw_batch theo dấu phẩy (bỏ các mục rỗng nếu chuỗi nhập trống)
      bad_codes <- invalid_codes(codes)
      valid_count <- len(codes) - len(bad_codes)
      in "Hợp lệ <valid_count>/<len(codes)> mã."
      NẾU len(bad_codes) > 0:
        in "Mã sai: " + nối bad_codes bằng ", "

    NGƯỢC LẠI NẾU choice == "4":
      In danh sách các đơn trong parcels

    NGƯỢC LẠI NẾU choice == "5":
      THOÁT vòng lặp

    NGƯỢC LẠI:
      in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
KẾT THÚC