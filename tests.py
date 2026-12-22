def test_addition():
    assert 2 + 3 == 5


def test_positive_expense():
    amount = 500
    assert amount > 0


def test_negative_expense():
    amount = -100
    assert amount < 0
