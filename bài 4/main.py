"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def _view_history(reader):
    print("1. Lịch sử quay lại  2. Lịch sử tiến tới")
    sub = input("Chọn loại lịch sử: ").strip()
    if sub == "1":
        items = history(reader, "back")
    elif sub == "2":
        items = history(reader, "forward")
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not items:
        print("(trống)")
    else:
        for code in items:
            print(code)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        try:
            if choice == "1":
                print(f"Đang đọc: {reader.current}")
            elif choice == "2":
                code_text = input("Mã bài: ")
                current_code = visit(reader, code_text)
                print(f"Đang đọc: {current_code}")
            elif choice == "3":
                current_code = go_back(reader)
                print(f"Đang đọc: {current_code}")
            elif choice == "4":
                current_code = go_forward(reader)
                print(f"Đang đọc: {current_code}")
            elif choice == "5":
                _view_history(reader)
            elif choice == "6":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
