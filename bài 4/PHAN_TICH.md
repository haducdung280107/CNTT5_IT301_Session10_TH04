# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bài đang đọc | Không nhập | `Đang đọc: <mã>` | Không có |
| 2. Mở bài | Mã bài (`str`) | `Đang đọc: <mã>` (xóa sạch `forward`, đẩy `current` cũ vào `back`) | Mã sai dạng: `Lỗi: Mã bài phải có dạng A và 3 chữ số`; mở lại đúng bài đang đọc: `Lỗi: Bạn đang đọc bài <mã>` |
| 3. Quay lại | Không nhập | `Đang đọc: <mã>` (`current` cũ vào `forward`, lấy cuối `back`) | `back` rỗng: `Lỗi: Không có bài để quay lại` |
| 4. Tiến tới | Không nhập | `Đang đọc: <mã>` (`current` cũ vào `back`, lấy đỉnh `forward`) | `forward` rỗng: `Lỗi: Không có bài để tiến tới` |
| 5. Xem lịch sử | Chọn `1` (quay lại) hoặc `2` (tiến tới) (`str`) | Các mã bài theo thứ tự sẽ tới (hoặc `(trống)`) | Chọn sai menu phụ: `Lựa chọn không hợp lệ.` |
| 6. Thoát / Menu chính | Lựa chọn (`str`) | Thoát chương trình | Chọn sai menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `reader = Reader()` (`current = "A100"`, `back = deque(maxlen=5)`, `forward = []`).
2. Lặp in menu chính (`1`–`6`) và đọc lựa chọn:
   - `1`: in `Đang đọc: {reader.current}`.
   - `2`: đọc mã bài, gọi `visit(reader, code_text)`, in `Đang đọc: {reader.current}`.
   - `3`: gọi `go_back(reader)`, in `Đang đọc: {reader.current}`.
   - `4`: gọi `go_forward(reader)`, in `Đang đọc: {reader.current}`.
   - `5`: in menu phụ (`1` quay lại, `2` tiến tới), gọi `history(reader, "back")` hoặc `history(reader, "forward")`, in từng mã hoặc `(trống)`.
   - `6`: dừng vòng lặp và thoát.
   - Khác `1`–`6`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`.
   - Bắt `ValueError` và in `Lỗi: {error}`.

## 3. Trạng thái sau từng thao tác

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo | `A100` | `[]` | `[]` |
| `go_back()` (rỗng) | `A100` | `[]` | `[]` |
| `visit("a201")` | `A201` | `['A100']` | `[]` |
| `visit("A202")` | `A202` | `['A100', 'A201']` | `[]` |
| `visit("A202")` (trùng) | `A202` | `['A100', 'A201']` | `[]` |

## 4. deque(maxlen) và Big-O

- Xóa phần tử đầu `list` (`pop(0)`) mỗi lần đầy tốn $O(n)$ vì phải dời toàn bộ phần tử phía sau sang trái, và dễ lệch chỉ số khi kết hợp cắt/đẩy lịch sử.
- `deque(maxlen=5)` khi `append` lúc đã đầy sẽ tự động bỏ phần tử cũ nhất ở đầu bên trái trong $O(1)$, giữ tối đa 5 bài gần nhất.
- Big-O các thao tác: `visit` là $O(1)$ (`append` vào `deque(maxlen=5)` và `clear()` list), `go_back` là $O(1)$ (`pop()` trên `deque` và `append()` trên `list`), `go_forward` là $O(1)$ (`pop()` trên `list` và `append()` trên `deque`), `history` là $O(k)$ với $k \le 5$ (gần như $O(1)$).
