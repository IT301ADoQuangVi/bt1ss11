# PHÂN TÍCH VÀ THIẾT KẾ

## 1. Mô hình dữ liệu

- `Draft.words`: danh sách các từ trong tin nhắn, theo đúng thứ tự hiển thị.
- `Draft.undo_stack`: lưu các thao tác đã thực hiện và có thể hoàn tác.
- `Draft.redo_stack`: lưu các thao tác vừa hoàn tác và có thể làm lại.
- Mỗi thao tác được biểu diễn bằng tuple `(loại_thao_tác, từ)`, trong đó loại là `"gõ"` hoặc `"xóa"`.
- Cả hai ngăn xếp dùng `ArrayStack`; đỉnh ngăn xếp nằm ở cuối list `_items`.
- Tin nhắn ban đầu là `Chào anh Hùng`. Ba từ ban đầu cũng được ghi vào undo theo thứ tự gõ để có thể hoàn tác về tin nhắn trống.

## 2. Input / Output và xử lý lỗi

| Chức năng | Input | Xử lý và Output | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem tin nhắn | Không có | Ghép `words` bằng dấu cách; in `Tin nhắn: ...`. Nếu không có từ, hiển thị `(trống)`. | Không có |
| 2. Gõ một từ | Chuỗi người dùng nhập | Bỏ khoảng trắng ở hai đầu; nếu hợp lệ thì thêm từ vào cuối, lưu `("gõ", từ)` vào undo, xóa redo; trả về từ và in nội dung mới. | Rỗng, chỉ có khoảng trắng, chứa khoảng trắng bên trong hoặc dài hơn 20 ký tự: `ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")`. |
| 3. Xóa từ cuối | Không có | Lấy từ cuối khỏi `words`, lưu `("xóa", từ)` vào undo, xóa redo; trả về từ đã xóa. | Tin nhắn rỗng: `ValueError("Tin nhắn đang trống")`. |
| 4. Hoàn tác | Không có | Lấy thao tác ở đỉnh undo. Nếu là `gõ`, bỏ từ cuối; nếu là `xóa`, thêm lại từ. Đẩy thao tác sang redo. | Undo rỗng: `ValueError("Không có thao tác để hoàn tác")`. |
| 5. Làm lại | Không có | Lấy thao tác ở đỉnh redo. Nếu là `gõ`, thêm lại từ; nếu là `xóa`, bỏ từ cuối. Đẩy thao tác về undo. | Redo rỗng: `ValueError("Không có thao tác để làm lại")`. |
| 6. Thoát | Lựa chọn `6` | In `Đã lưu bản nháp. Tạm biệt!` và kết thúc vòng lặp. | Lựa chọn không phải từ `1` đến `6`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` rồi tiếp tục menu. |

### Các bẫy cần xử lý

1. **Hoàn tác thao tác xóa:** thao tác `("xóa", từ)` phải được đảo ngược bằng cách thêm lại chính từ đó vào cuối `words`.
2. **Có thao tác mới sau hoàn tác:** mỗi lần gõ hoặc xóa thành công đều tạo lịch sử undo mới và xóa toàn bộ redo. Vì vậy không thể làm lại nhánh thao tác cũ.
3. **Hoàn tác hết:** khi undo rỗng, báo đúng `Không có thao tác để hoàn tác`; nội dung tin nhắn là `(trống)` khi mọi từ đã được hoàn tác.
4. **Peek không lấy phần tử:** `peek()` chỉ đọc `_items[-1]`, không thay đổi list nên gọi nhiều lần vẫn trả cùng phần tử và `size()` không đổi.
5. **Dữ liệu sai:** từ rỗng, có khoảng trắng bên trong hoặc quá 20 ký tự đều bị từ chối; xóa khi tin nhắn rỗng và hoàn tác/làm lại khi stack tương ứng rỗng đều báo lỗi nghiệp vụ. Menu sai không làm dừng chương trình.

## 3. Luồng chương trình

### Vòng lặp menu

```text
Tạo Draft
Đặt words = ["Chào", "anh", "Hùng"]
Đưa lần lượt ("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng") vào undo
Lặp:
    In menu và nhận lựa chọn
    Nếu lựa chọn = 1: hiển thị tin nhắn
    Nếu lựa chọn = 2: nhận từ, gọi type_word
    Nếu lựa chọn = 3: gọi delete_word
    Nếu lựa chọn = 4: gọi undo
    Nếu lựa chọn = 5: gọi redo
    Nếu lựa chọn = 6: thông báo và thoát vòng lặp
    Nếu lựa chọn khác: thông báo lựa chọn không hợp lệ
    Nếu thao tác phát sinh ValueError: in "Lỗi: " kèm nội dung lỗi và tiếp tục vòng lặp
```

### Quy tắc hai ngăn xếp

- **Gõ từ:** thêm từ vào `words`, push `("gõ", từ)` vào undo, làm rỗng redo.
- **Xóa từ:** pop từ cuối `words`, push `("xóa", từ)` vào undo, làm rỗng redo.
- **Hoàn tác:** pop undo, đảo ngược tác động lên `words`, push thao tác vừa lấy vào redo.
- **Làm lại:** pop redo, thực hiện lại tác động lên `words`, push thao tác vừa lấy vào undo.

## 4. Trạng thái hai ngăn xếp theo màn hình mẫu

Quy ước: phần tử bên phải là đỉnh stack; `[]` là ngăn xếp rỗng. Các trạng thái bắt đầu từ trước thao tác đầu tiên.

| Bước | Thao tác | Tin nhắn | Undo (đáy → đỉnh) | Redo (đáy → đỉnh) |
|---|---|---|---|---|
| 0 | Khởi tạo | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")]` | `[]` |
| 1 | Xem tin nhắn | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")]` | `[]` |
| 2 | Xóa `Hùng` | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")]` | `[]` |
| 3 | Gõ `Lan` | `Chào anh Lan` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng"), ("gõ", "Lan")]` | `[]` |
| 4 | Hoàn tác | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")]` | `[("gõ", "Lan")]` |

## 5. Vì sao đỉnh stack ở cuối list?

| Cách đặt đỉnh | `push` | `pop` | Giải thích |
|---|---:|---:|---|
| Cuối list | O(1) trung bình | O(1) | `append()` thêm cuối và `pop()` bỏ cuối, không phải dịch chuyển các phần tử còn lại. |
| Đầu list | O(n) | O(n) | `insert(0, ...)` và `pop(0)` phải dịch chuyển các phần tử phía sau để lấp/chừa vị trí đầu. |

Vì vậy đặt đỉnh ở cuối list giúp hai thao tác chính của stack có độ phức tạp O(1) trung bình, phù hợp với nguyên tắc LIFO và hiệu quả hơn cách đặt đỉnh ở đầu.

## 6. Phân chia trách nhiệm

- `soan_tin.py`: chỉ chứa cấu trúc dữ liệu và nghiệp vụ; không gọi `input()` hoặc `print()`.
- `main.py`: nhận dữ liệu, hiển thị menu/kết quả, bắt lỗi để chương trình tiếp tục chạy.
- `kiem_tra.py`: giữ nguyên bộ kiểm tra được cung cấp.
