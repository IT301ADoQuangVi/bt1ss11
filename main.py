"""Chương trình menu dòng lệnh soạn tin nhắn Zalo. Chạy: python main.py"""
from soan_tin import Draft, type_word, delete_word, undo, redo


def show_menu():
    """In menu chính."""
    print()
    print("===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    """Vòng lặp menu; lỗi ở một thao tác không làm dừng chương trình."""
    draft = Draft()
    draft.words = ["Chào", "anh", "Hùng"]
    for word in draft.words:
        draft.undo_stack.push(("gõ", word))

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                print(f"Tin nhắn: {draft.text()}")
            elif choice == "2":
                type_word(draft, input("Từ: "))
                print(f"Tin nhắn: {draft.text()}")
            elif choice == "3":
                word = delete_word(draft)
                print(f'Đã xóa "{word}". Tin nhắn: {draft.text()}')
            elif choice == "4":
                operation, word = undo(draft)
                print(f'Đã hoàn tác ({operation} "{word}"). Tin nhắn: {draft.text()}')
            elif choice == "5":
                operation, word = redo(draft)
                print(f'Đã làm lại ({operation} "{word}"). Tin nhắn: {draft.text()}')
            elif choice == "6":
                print("Đã lưu bản nháp. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
