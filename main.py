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


def main():
    """Vòng lặp menu."""
    reader = Reader()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ")

        try:
            if choice == "1":
                print("Đang đọc: " + reader.current)

            elif choice == "2":
                code = input("Mã bài: ")
                print("Đang đọc: " + visit(reader, code))

            elif choice == "3":
                print("Đang đọc: " + go_back(reader))

            elif choice == "4":
                print("Đang đọc: " + go_forward(reader))

            elif choice == "5":
                print("1. Danh sách quay lại")
                print("2. Danh sách tiến tới")
                sub_choice = input("Chọn lịch sử: ")

                if sub_choice == "1":
                    result = history(reader, "back")
                    if len(result) == 0:
                        print("(trống)")
                    else:
                        print(", ".join(result))

                elif sub_choice == "2":
                    result = history(reader, "forward")
                    if len(result) == 0:
                        print("(trống)")
                    else:
                        print(", ".join(result))

                else:
                    print("Lựa chọn không hợp lệ.")

            elif choice == "6":
                print("Cảm ơn bạn đã đọc VnExpress!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        except ValueError as e:
            print("Lỗi: " + str(e))


if __name__ == "__main__":
    main()