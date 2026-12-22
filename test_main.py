from main import kurang, tambah


def test_tambah():
    assert tambah(4, 6) == 10
    assert tambah(-2, 5) == 3


def test_kurang():
    assert kurang(10, 4) == 6
    assert kurang(3, 7) == -4
