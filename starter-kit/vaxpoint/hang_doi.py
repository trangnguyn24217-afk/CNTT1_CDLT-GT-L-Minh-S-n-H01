"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng khách tiêm chờ tiêm của trung tâm VaxPoint.

Khách tiêm đến trước được tiêm trước. Mỗi phần tử trong hàng là mã tiêm chủng (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (khách tiêm sắp được tiêm)
        self.tail = None    # node cuối hàng (khách tiêm vừa đến)
        self._size = 0

    def is_empty(self):
        return self.head is None

    def peek(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        ket_qua = []
        hien_tai = self.head
        while hien_tai is not None:
            ket_qua.append(hien_tai.value)
            hien_tai = hien_tai.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._size += 1

    def dequeue(self):
        """Lấy giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")."""
        value = self.peek()
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        return self._size

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị value. Có thì trả True, không có thì trả False."""
        truoc = None
        hien_tai = self.head
        while hien_tai is not None:
            if hien_tai.value == value:
                if truoc is None:
                    self.head = hien_tai.next
                else:
                    truoc.next = hien_tai.next
                if hien_tai is self.tail:
                    self.tail = truoc
                self._size -= 1
                return True
            truoc = hien_tai
            hien_tai = hien_tai.next
        return False
