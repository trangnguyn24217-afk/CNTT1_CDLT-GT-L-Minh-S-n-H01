"""Mục 4.3 và 4.4: danh sách lịch tiêm trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichTiem:
    def __init__(self):
        self.ds_tiem = []
        self._lich_su = ArrayStack()
        self._lam_lai = ArrayStack()

    def dat_tiem(self, ma_tiem):
        self.ds_tiem.append(ma_tiem)
        self._lich_su.push(("dat", ma_tiem))
        self._lam_lai = ArrayStack()   # thao tác mới: bỏ hết các thao tác chờ làm lại

    def huy_tiem(self, ma_tiem):
        if ma_tiem not in self.ds_tiem:
            return False
        vi_tri = self.ds_tiem.index(ma_tiem)
        del self.ds_tiem[vi_tri]
        self._lich_su.push(("huy", ma_tiem, vi_tri))
        self._lam_lai = ArrayStack()
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        if thao_tac[0] == "dat":
            self.ds_tiem.pop()                       # đặt lịch luôn thêm ở cuối
        else:
            self.ds_tiem.insert(thao_tac[2], thao_tac[1])
        self._lam_lai.push(thao_tac)
        return thao_tac[1]

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "dat":
            self.ds_tiem.append(thao_tac[1])
        else:
            del self.ds_tiem[thao_tac[2]]
        self._lich_su.push(thao_tac)
        return thao_tac[1]
