def add(a: int, b: int) -> int:
    return a + b


def test_add():
    assert add(4, 3) == 7


test_add()

print("Test passed!")
