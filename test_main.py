from main import tambah


def test_tambah():
    assert tambah(4, 6) == 10
    assert tambah(-2, 5) == 3
