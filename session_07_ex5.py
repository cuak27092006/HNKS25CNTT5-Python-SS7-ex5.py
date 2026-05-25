print("=== HỆ THỐNG CHUẨN HÓA ĐĂNG KÝ KHÓA HỌC ===")

n = int(input("Nhập số lượng phiếu đăng ký: "))

if n <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(n):
        print(f"\n--- Phiếu {i + 1} ---")
        raw_data = input("Nhập thông tin: ")

        parts = raw_data.split("|")

        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        name = parts[0].strip().title()
        course = parts[1].strip().title()
        student_id = parts[2].strip().upper()
        email = parts[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm_code = student_id + "_" + course.upper().replace(" ", "-")

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", name)
        print("Khóa học:", course)
        print("Mã học viên:", student_id)
        print("Email:", email)
        print("Mã xác nhận:", confirm_code)