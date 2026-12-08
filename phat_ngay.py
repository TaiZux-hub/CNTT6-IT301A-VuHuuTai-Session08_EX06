class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_first(self, code):
        node = Node(code, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def add_last(self, code):
        node = Node(code)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, code):
        current = self.head
        while current is not None:
            if current.value == code:
                return current
            current = current.next
        return None

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


def play_now(playlist, code):
    """Đưa bài đã có lên đầu; không thay đổi số node của danh sách."""
    if playlist.head is None:
        return False

    # Trường hợp bài đã ở đầu: không cần thay đổi liên kết.
    if playlist.head.value == code:
        return True

    # Tìm node cần chuyển và node đứng ngay trước nó.
    prev = playlist.head
    current = playlist.head.next

    while current is not None and current.value != code:
        prev = current
        current = current.next

    # Không tìm thấy mã bài.
    if current is None:
        return False

    # Gỡ current khỏi vị trí cũ.
    prev.next = current.next

    # Nếu current là node cuối, tail phải lùi về prev.
    if current is playlist.tail:
        playlist.tail = prev

    # Đưa chính node đó lên đầu, không tạo node mới.
    current.next = playlist.head
    playlist.head = current

    # size không đổi vì chỉ di chuyển node, không thêm hoặc xóa bài.
    return True


if __name__ == "__main__":
    playlist = Playlist()
    for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
        playlist.add_last(code)

    print("Phát ngay ZM003:", play_now(playlist, "ZM003"))
    print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)
    print("Phát ngay ZM004:", play_now(playlist, "ZM004"))
    print("Danh sách phát:", playlist.to_text(), "| bài cuối:", playlist.tail.value)
    print("Phát ngay ZM004 lần nữa:", play_now(playlist, "ZM004"))
    print("Phát ngay ZM999:", play_now(playlist, "ZM999"))
    playlist.add_last("ZM005")
    print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)

    # Danh sách mới tạo, chưa có bài nào.
    empty = Playlist()
    print("Phát ngay trên danh sách mới:", play_now(empty, "ZM001"))
