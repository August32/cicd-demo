from app import VERSION, add


def test_add():
    assert add(2, 3) == 5


def test_version():
    assert VERSION == "v1.0"