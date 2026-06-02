# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP 
# Phân tích Input/Output cho từng hàm:
#
#   validate_score(score_input)
#     - Input : chuỗi ký tự người dùng nhập vào (str)
#     - Output: True nếu hợp lệ (số, trong [0, 10]), False nếu không hợp lệ (bool)
#
#   find_student_by_id(student_list, student_id)
#     - Input : danh sách học viên (list), mã học viên cần tìm (str)
#     - Output: index (int) của học viên trong list, hoặc -1 nếu không tìm thấy
#
#   get_rank(average_score)
#     - Input : điểm trung bình (float)
#     - Output: chuỗi xếp loại (str) — "Giỏi" / "Khá" / "Trung bình" / "Yếu"
#
#   display_students(student_list)
#     - Input : danh sách học viên (list)
#     - Output: in danh sách ra màn hình, không trả về giá trị (None)
#
#   add_student(student_list)
#     - Input : danh sách học viên (list), nhận thêm dữ liệu từ bàn phím
#     - Output: thêm học viên mới vào list, in thông báo, không trả về giá trị (None)
#
#   update_score(student_list)
#     - Input : danh sách học viên (list), nhận mã và điểm mới từ bàn phím
#     - Output: cập nhật điểm trong list, in thông báo, không trả về giá trị (None)
#
#   evaluate_students(student_list)
#     - Input : danh sách học viên (list)
#     - Output: in bảng xếp loại ra màn hình, không trả về giá trị (None)
#
# Tại sao tách thành nhiều hàm thay vì viết dồn vào một file?
#
#   - Tái sử dụng: validate_score dùng ở cả add_student lẫn update_score,
#     find_student_by_id dùng ở cả add_student (kiểm tra trùng) lẫn update_score
#     (tìm để sửa) -> tránh lặp code.
#   - Dễ bảo trì: khi cần thay đổi thang điểm xếp loại, chỉ sửa get_rank,
#     không cần tìm khắp file.
#   - Dễ đọc: vòng while chính chỉ gọi tên hàm, ai đọc cũng hiểu luồng chương trình
#     mà không cần đọc từng dòng logic chi tiết.
#   - Dễ kiểm thử: mỗi hàm nhỏ có thể test độc lập, phát hiện lỗi nhanh hơn
#     so với debug một khối code khổng lồ.
#

# Dữ liệu ban đầu
students = [
    {"student_id": "RA001", "name": "Nguyễn Văn A", "math_score": 8.5, "english_score": 7.0},
    {"student_id": "RA002", "name": "Trần Thị B",   "math_score": 9.0, "english_score": 9.5},
]


def validate_score(score_input):
    """Kiểm tra điểm hợp lệ: phải là số, trong khoảng 0 đến 10."""
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return True
        return False
    except ValueError:
        return False


def find_student_by_id(student_list, student_id):
    """Tìm index của học viên trong danh sách theo mã. Trả về -1 nếu không tìm thấy."""
    for i, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return i
    return -1


def get_rank(average_score):
    """Xếp loại học lực dựa trên điểm trung bình."""
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


def display_students(student_list):
    """Chức năng 1: Hiển thị danh sách học viên."""
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for i, s in enumerate(student_list, start=1):
        print(f"{i}. Mã: {s['student_id']} | Tên: {s['name']:<15} | Toán: {s['math_score']} | Anh: {s['english_score']}")


def add_student(student_list):
    """Chức năng 2: Thêm học viên mới vào danh sách."""
    student_id = input("Mã Học Viên: ").strip()

    # Kiểm tra trùng mã
    if find_student_by_id(student_list, student_id) != -1:
        print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        return

    # Tên không được để trống
    name = input("Tên học viên: ").strip()
    while not name:
        print("Tên học viên không được để trống, vui lòng nhập lại.")
        name = input("Tên học viên: ").strip()
    name = name.title()  # Viết hoa chữ cái đầu mỗi từ

    # Nhập và kiểm tra điểm Toán
    math_input = input("Nhập Điểm Toán: ").strip()
    while not validate_score(math_input):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10, vui lòng nhập lại.")
        math_input = input("Nhập Điểm Toán: ").strip()

    # Nhập và kiểm tra điểm Anh
    english_input = input("Nhập Điểm Anh: ").strip()
    while not validate_score(english_input):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10, vui lòng nhập lại.")
        english_input = input("Nhập Điểm Anh: ").strip()

    student_list.append({
        "student_id": student_id,
        "name": name,
        "math_score": float(math_input),
        "english_score": float(english_input),
    })
    print("Thêm học viên thành công!")


def update_score(student_list):
    """Chức năng 3: Cập nhật điểm thi theo mã học viên."""
    student_id = input("Nhập mã học viên cần cập nhật: ").strip()
    index = find_student_by_id(student_list, student_id)

    if index == -1:
        print(f"Không tìm thấy học viên mang mã [{student_id}]!")
        return

    # Cập nhật điểm Toán
    math_input = input("Nhập điểm Toán mới: ").strip()
    while not validate_score(math_input):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10, vui lòng nhập lại.")
        math_input = input("Nhập điểm Toán mới: ").strip()

    # Cập nhật điểm Anh
    english_input = input("Nhập điểm Anh mới: ").strip()
    while not validate_score(english_input):
        print("Điểm không hợp lệ, phải là số từ 0 đến 10, vui lòng nhập lại.")
        english_input = input("Nhập điểm Anh mới: ").strip()

    student_list[index]["math_score"] = float(math_input)
    student_list[index]["english_score"] = float(english_input)
    print("Cập nhật điểm thành công!")


def evaluate_students(student_list):
    """Chức năng 4: Đánh giá học lực toàn bộ học viên."""
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for s in student_list:
        avg = (s["math_score"] + s["english_score"]) / 2
        rank = get_rank(avg)
        print(f"Mã: {s['student_id']} | Tên: {s['name']:<15} | ĐTB: {avg:.2f} | Xếp loại: {rank}")


def display_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")


while True:
    display_menu()
    choice = input("Lựa chọn của bạn: ").strip()

    if choice == "1":
        display_students(students)
    elif choice == "2":
        add_student(students)
    elif choice == "3":
        update_score(students)
    elif choice == "4":
        evaluate_students(students)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")