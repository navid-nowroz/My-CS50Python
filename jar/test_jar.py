from jar import Jar
import pytest


def test_init():
    jar = Jar()
    assert [jar.capacity, jar.size] == [12, 0]
    with pytest.raises(ValueError):
        jar = Jar(capacity=-1)
    with pytest.raises(ValueError):
        jar = Jar(size=13)
    with pytest.raises(ValueError):
        jar = Jar(capacity=1, size=2)

def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar()
    with pytest.raises(ValueError):
        jar.deposit(100)
    with pytest.raises(ValueError):
        jar.deposit(18)


def test_withdraw():
    jar = Jar()
    with pytest.raises(ValueError):
        jar.withdraw(1)
