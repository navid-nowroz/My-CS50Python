from um import count

def test_1um():
    assert count("um") == 1

def test_um():
    assert count("um?") == 1

def test_umt():
    assert count("Um, thanks, um.......") == 2

def test_uminword():
    assert count("Yummy") == 0
