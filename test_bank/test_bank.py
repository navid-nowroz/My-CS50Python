import bank

def test_else():
    assert bank.value("What's up?") == 100
    assert bank.value("what's up?") == 100

def test_h():
    assert bank.value("hi jack.") == 20
    assert bank.value("How are you?") == 20

def test_hello():
    assert bank.value("hello, hr. hack.") == 0
    assert bank.value("Hello") == 0
