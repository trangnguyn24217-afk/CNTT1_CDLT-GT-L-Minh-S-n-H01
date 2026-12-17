"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue

def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()
    for ma in ["VX-111", "VX-222", "VX-333"]:
        q.enqueue(ma)
    assert q.roi_hang("VX-333") is True
    assert q.to_list() == ["VX-111", "VX-222"]
    assert q.size() == 2
    assert q.tail.value == "VX-222"
    assert q.tail.next is None
    q.enqueue("VX-444")
    assert q.to_list() == ["VX-111", "VX-222", "VX-444"]
    assert q.size() == 3


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()
    for ma in ["VX-111", "VX-222", "VX-333"]:
        q.enqueue(ma)
    assert q.roi_hang("VX-111") is True
    assert q.to_list() == ["VX-222", "VX-333"]
    assert q.size() == 2
    assert q.head.value == "VX-222"
    assert q.peek() == "VX-222"

