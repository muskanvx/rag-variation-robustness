import pytest

from src.metrics import mrr, recall_at_k

# 3 questions: gold found at rank 1, at rank 3, and not found
RETRIEVED = [["p1", "p2", "p3"], ["p4", "p5", "p6"], ["p7", "p8", "p9"]]
GOLD = ["p1", "p6", "p0"]


def test_recall_at_1():
    assert recall_at_k(RETRIEVED, GOLD, k=1) == pytest.approx(1 / 3)


def test_recall_at_3():
    #what should Recall@3 be?
    assert recall_at_k(RETRIEVED, GOLD, k=3) == pytest.approx(2 / 3)


#Mean reciprocal rank
def test_mrr():
    assert mrr(RETRIEVED, GOLD) == pytest.approx((1 + 1/3 + 0) / 3)
    