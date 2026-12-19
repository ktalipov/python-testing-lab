def is_adult(age: int) -> bool:
    """Check whether a person is at least 18 years old."""
    return age >= 18


def test_adult():
    assert is_adult(25)


def test_exactly_eighteen():
    assert is_adult(18)


def test_minor():
    assert not is_adult(17)


def test_zero_age():
    assert not is_adult(0)


test_adult()
test_exactly_eighteen()
test_minor()
test_zero_age()

print("All tests passed!")
