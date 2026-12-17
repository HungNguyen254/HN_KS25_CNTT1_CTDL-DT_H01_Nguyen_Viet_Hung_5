"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    # HOAN_THIEN
    queue = LinkedQueue()
    queue.enqueue("DG01")
    queue.enqueue("DG02")
    queue.enqueue("DG03")
    result = queue.roi_hang("DG03")
    assert result == True
    assert queue.to_list() == ["DG01", "DG02"]
    assert queue.dequeue() == "DG01"
    assert queue.dequeue() == "DG02"
    assert queue.is_empty() == True


def test_roi_don_giat_dau_hang():
    # HOAN_THIEN
    queue = LinkedQueue()
    queue.enqueue("DG01")
    queue.enqueue("DG02")
    queue.enqueue("DG03")
    result = queue.roi_hang("DG01")
    assert result == True
    assert queue.to_list() == ["DG02", "DG03"]
    assert queue.dequeue() == "DG02"
    assert queue.dequeue() == "DG03"
    assert queue.is_empty() == True
