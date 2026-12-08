# PHÂN TÍCH LỖI `play_now`

## 1. `size` tăng sai sau lần gọi đầu

Ở lần gọi `play_now(playlist, "ZM003")`, mã cũ gỡ node `ZM003` khỏi vị trí cũ rồi gọi:

```python
playlist.add_first(code)
```

`add_first` tăng `size` thêm 1. Nhưng thao tác này chỉ chuyển một node đã tồn tại, không tạo thêm bài mới. Mã cũ thiếu `playlist.size -= 1` ngay khi gỡ node (trước khi gọi `add_first`). Vì vậy `size` từ 4 thành 5 thay vì giữ nguyên 4.

Cách sửa tốt hơn là không gọi `add_first`: giữ nguyên node được tìm thấy và nối chính node đó lên đầu. Khi chỉ di chuyển node, `size` không thay đổi.

## 2. Gỡ bài cuối nhưng không cập nhật `tail`

Ở lần gọi thứ hai, `ZM004` đang là node cuối. Sau câu lệnh:

```python
prev.next = prev.next.next
```

liên kết từ node đứng trước `ZM004` được đổi thành `None`, nhưng `tail` vẫn trỏ tới node `ZM004` đã bị tách khỏi danh sách.

Cần cập nhật `tail` thành `prev` ngay sau khi gỡ node, khi phát hiện node cần chuyển chính là `playlist.tail`:

```python
if current is playlist.tail:
    playlist.tail = prev
```

## 3. Không xử lý node `head`

Vòng lặp cũ bắt đầu bằng `prev = playlist.head` và chỉ kiểm tra `prev.next.value`. Vì vậy nó chỉ xét các node đứng sau `head`, không xét chính node `head`.

Khi gọi `play_now` với mã đang ở đầu, vòng lặp không tìm thấy node đó. Sau vòng lặp, mã cũ vẫn gọi `add_first(code)`, tạo một node mới có cùng mã. Vì thế danh sách xuất hiện hai bài `ZM004`. Cần kiểm tra `playlist.head.value == code` trước khi tìm kiếm; nếu đúng thì trả về `True` ngay.

## 4. Không tìm thấy bài vẫn thêm mã lạ

Với `ZM999`, vòng lặp lần lượt đi qua các node và kết thúc khi `prev.next is None`. Điều đó chỉ có nghĩa là đã đến cuối danh sách, không có nghĩa là đã tìm thấy bài.

Mã cũ không kiểm tra kết quả tìm kiếm, vẫn gọi `add_first("ZM999")` rồi trả về `True`. Cần kiểm tra `current is None`; nếu đúng thì trả về `False` ngay và không thay đổi danh sách.

## 5. Vì sao `ZM005` không xuất hiện?

Sau lần gỡ `ZM004` ở cuối, mã cũ không cập nhật `tail`. `tail` vẫn trỏ tới node `ZM004` đã bị tách khỏi chuỗi bắt đầu tại `head`.

Khi `add_last("ZM005")` chạy, nó nối `ZM005` vào `tail.next` (tức sau node `ZM004` cũ), nhưng node đó không còn reachable từ `head`. Vì vậy duyệt danh sách từ `head` không thấy `ZM005`.

## 6. Vì sao danh sách rỗng gây `AttributeError`?

Khi danh sách rỗng, `playlist.head` là `None`. Mã cũ gán `prev = playlist.head`, sau đó truy cập `prev.next`. Đây là truy cập thuộc tính `next` trên `None`, nên phát sinh `AttributeError`.

Phải kiểm tra danh sách rỗng trước khi truy cập `head.next`; nếu `playlist.head is None` thì trả về `False`.

## 7. Thứ tự các trường hợp cần kiểm tra

1. **Danh sách rỗng** (`head is None`): trả về `False`.
2. **Bài đã ở đầu** (`head.value == code`): trả về `True`, không thay đổi liên kết.
3. **Tìm từ node thứ hai trở đi**:
   - Không tìm thấy (`current is None`): trả về `False`, danh sách giữ nguyên.
   - Tìm thấy: gỡ node khỏi vị trí cũ; nếu node là `tail`, cập nhật `tail = prev`; sau đó nối node lên đầu và trả về `True`.

## 8. Độ phức tạp Big-O

`play_now` có độ phức tạp thời gian **O(n)** với `n` là số bài trong danh sách. Chi phí chính nằm ở vòng lặp tìm node có mã `code`: trong trường hợp xấu nhất phải duyệt gần như toàn bộ danh sách. Các thao tác cập nhật `next`, `head`, `tail` sau khi tìm thấy đều là O(1).

Bộ nhớ phụ là **O(1)** vì chỉ dùng một số biến tham chiếu (`prev`, `current`) và di chuyển node có sẵn, không tạo danh sách phụ.
