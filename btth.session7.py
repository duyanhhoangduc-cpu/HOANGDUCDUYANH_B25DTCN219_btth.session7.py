raw_input = "   nGuyen vaN aN  ;  2004   "
while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":

        print("\nDữ liệu gốc:")
        print(raw_input)

    elif choice == "2":

        parts = raw_input.split(";")

        full_name = parts[0].strip().title()
        birth_year = parts[1].strip()

        age = 2026 - int(birth_year)

        print("\n===== THÔNG TIN THÀNH VIÊN =====")
        print("Họ tên:", full_name)
        print("Năm sinh:", birth_year)
        print("Tuổi:", age)

    elif choice == "3":

        parts = raw_input.split(";")

        full_name = parts[0].strip().title()
        birth_year = parts[1].strip()

        name_parts = full_name.split()

        first_name = name_parts[0]
        middle_name = name_parts[1]
        last_name = name_parts[2]

        email = (
            first_name[0] +
            middle_name[0] +
            last_name
        ).lower() + "@company.com"

        member_id = last_name.upper() + birth_year[-2:]

        print("\n===== THẺ THÀNH VIÊN =====")
        print(f"{'Họ tên:':15}{full_name}")
        print(f"{'Email:':15}{email}")
        print(f"{'Mã ID:':15}{member_id}")

    elif choice == "4":
        print("Tạm biệt!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

# Chương trình dùng while True để menu hoạt động liên tục cho đến khi chọn thoát
# Dữ liệu được tách bằng dấu ; rồi strip() để xóa khoảng trắng dư
# title() giúp họ tên hiển thị đúng format chữ cái đầu viết ho
# Tuổi được tính bằng cách lấy năm hiện tại trừ năm sinh
# Email được tạo bằng ký tự đầu của họ, tên đệm và tên chính rồi chuyển thành chữ thường
# Mã ID được tạo bằng tên chính viết hoa kết hợp 2 số cuối năm sinh bằng slicing
# Nếu nhập sai menu, chương trình sẽ báo lỗi và hiển thị lại menu