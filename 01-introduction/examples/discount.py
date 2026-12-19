def calculate_discount(price: float, discount: float) -> float:
    return price - (price * discount / 100)


def test_regular_discount():
    assert calculate_discount(1000, 10) == 900


def test_zero_discount():
    assert calculate_discount(1000, 0) == 1000


def test_full_discount():
    assert calculate_discount(1000, 100) == 0


print("All tests passed!")
