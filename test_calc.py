from calc import summa


def test_summa_ok():
    assert summa(2, 3) == 5


def test_summa_not():
    assert summa(3, 3) == 5



