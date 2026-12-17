"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue

def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)

    assert q.roi_hang(30) is True

    q.enqueue(40)

    assert q.to_list() == [10, 20, 40]
    assert q.head.value == 10
    assert q.tail.value == 40
    assert q.size() == 3
    assert q.tail.next is None


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()

    assert q.roi_hang(10) is False
    assert q.is_empty() is True
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0

    q.enqueue(10)

    assert q.roi_hang(20) is False
    assert q.to_list() == [10]
    assert q.head is q.tail
    assert q.size() == 1

    assert q.roi_hang(10) is True
    assert q.is_empty() is True
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0

