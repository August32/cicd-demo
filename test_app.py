from app import VERSION, add, multiply


def test_add():
    assert add(2, 3) == 5


def test_multiply():
    assert multiply(4, 5) == 20


def test_version():
    assert VERSION == "v2.0"