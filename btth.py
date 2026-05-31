"""
Input:
NguồnKiểuMô tảraw_inputstr" nGuyen vaN aN ; 2004 " — thô, khai báo sẵnLựa chọn menustr → validateNgười dùng nhập
Output theo từng chức năng:
CNĐầu ra1In nguyên raw_input2Họ tên Title Case + tuổi tính từ năm 20263Thẻ thành viên: Họ tên, Mã ID, Email4"Chương trình đã dừng!" → thoát

1.2 Đề Xuất Giải Pháp

Tách dữ liệu: raw_input.split(";") → phần [0] là họ tên, [1] là năm sinh
Title Case: .strip().title()
Tuổi: 2026 - int(nam_sinh.strip())
Họ/Tên đệm/Tên chính: .split() trên chuỗi họ tên đã chuẩn hóa → words[0], words[1], words[-1]
Email: (ho[0] + ten_dem[0] + ten_chinh).lower() + "@company.com"
Mã ID: ten_chinh.upper() + nam_sinh[-2:] — dùng slicing [-2:]
"""


# --- Dữ liệu thô khai báo sẵn ---
raw_input = "  nGuyen vaN aN  ;  2004  "

# Năm hiện tại dùng để tính tuổi (giả định theo đề bài)
NAM_HIEN_TAI = 2026

# -------------------------------------------------------
# VÒNG LẶP CHÍNH
# -------------------------------------------------------
while True:

    # In menu
    print()
    print("===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=" * 38)
    lua_chon = input("Nhập lựa chọn của bạn (1-4): ").strip()

    # -------------------------------------------------------
    # Xử lý ngoại lệ: nhập ký tự hoặc số ngoài 1-4
    # -------------------------------------------------------
    if not lua_chon.isdigit() or lua_chon not in ("1", "2", "3", "4"):
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    # -------------------------------------------------------
    # CHỨC NĂNG 1: Hiển thị chuỗi dữ liệu gốc
    # -------------------------------------------------------
    if lua_chon == "1":
        print()
        print("Chuỗi dữ liệu gốc hiện tại:")
        print(f"'{raw_input}'")

    # -------------------------------------------------------
    # CHỨC NĂNG 2: Chuẩn hóa Họ tên và tính Tuổi
    # -------------------------------------------------------
    elif lua_chon == "2":

        # Tách chuỗi thành 2 phần: họ tên (trước ;) và năm sinh (sau ;)
        vi_tri_chm = raw_input.index(";")          # Tìm vị trí dấu ;
        phan_ho_ten = raw_input[:vi_tri_chm]       # Cắt phần họ tên
        phan_nam    = raw_input[vi_tri_chm + 1:]   # Cắt phần năm sinh

        # Làm sạch khoảng trắng thừa + chuyển về Title Case
        ho_ten_chuan = phan_ho_ten.strip().title()

        # Làm sạch năm sinh và tính tuổi
        nam_sinh_str = phan_nam.strip()
        tuoi = NAM_HIEN_TAI - int(nam_sinh_str)

        # In kết quả
        print()
        print("[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:")
        print(f"- Họ và tên: {ho_ten_chuan}")
        print(f"- Tuổi hiện tại: {tuoi} tuổi")

    # -------------------------------------------------------
    # CHỨC NĂNG 3: Tạo Mã ID và Email tự động
    # -------------------------------------------------------
    elif lua_chon == "3":

        # Tách chuỗi thành 2 phần: họ tên và năm sinh
        vi_tri_chm = raw_input.index(";")
        phan_ho_ten = raw_input[:vi_tri_chm]
        phan_nam    = raw_input[vi_tri_chm + 1:]

        # Chuẩn hóa họ tên về Title Case, năm sinh strip khoảng trắng
        ho_ten_chuan = phan_ho_ten.strip().title()   # "Nguyen Van An"
        nam_sinh_str = phan_nam.strip()              # "2004"

        # Tách từng từ trong họ tên bằng split()
        # ho_ten_chuan = "Nguyen Van An"
        # → words[0] = "Nguyen" (Họ)
        # → words[1] = "Van"    (Tên đệm)
        # → words[-1] = "An"    (Tên chính — luôn lấy từ cuối)
        words = ho_ten_chuan.split()

        ho        = words[0]     # "Nguyen"
        ten_dem   = words[1]     # "Van"
        ten_chinh = words[-1]    # "An"

        # --- Tạo Mã ID ---
        # Quy tắc: Tên chính viết HOA + 2 số cuối năm sinh (slicing [-2:])
        # Ví dụ: "AN" + "04" → "AN04"
        ma_id = ten_chinh.upper() + nam_sinh_str[-2:]

        # --- Tạo Email ---
        # Quy tắc: chữ cái đầu Họ + chữ cái đầu Tên đệm + Tên chính → viết thường → @company.com
        # Ví dụ: "n" + "v" + "an" → "nvan" → "nvan@company.com"
        email = (ho[0] + ten_dem[0] + ten_chinh).lower() + "@company.com"

        # In thẻ thành viên dạng bảng căn lề bằng f-string
        do_rong = 40
        print()
        print("+" + "-" * do_rong + "+")
        print("|" + "THẺ THÀNH VIÊN MỚI".center(do_rong) + "|")
        print("+" + "-" * do_rong + "+")
        print(f"| {'Họ và tên':<12}: {ho_ten_chuan:<{do_rong - 16}}|")
        print(f"| {'Mã ID':<12}: {ma_id:<{do_rong - 16}}|")
        print(f"| {'Email':<12}: {email:<{do_rong - 16}}|")
        print("+" + "-" * do_rong + "+")

    # -------------------------------------------------------
    # CHỨC NĂNG 4: Thoát chương trình
    # -------------------------------------------------------
    elif lua_chon == "4":
        print()
        print("Chương trình đã dừng!")
        break