from numb3rs import validate

def test_pattern():
    assert validate("2.32.32.25.45") == False
    assert validate("2.15.35") == False
    assert validate("2.2.2.2.") == False
    assert validate(".2.2.2.2") == False
    assert validate(".2.2.") == False


def test_type():
    assert validate("cat") == False
    assert validate("hi") == False
    assert validate("2 3.34.34.3") == False
    assert validate("3s.34c.3.9") == False
    assert validate("2,3,3,3") == False


def test_numb():
    assert validate("271.221.33.0") == False
    assert validate("2222.23.45.54") == False
    assert validate("2.2.2.2") == True
    assert validate("255.255.255.255") == True
    assert validate("0.0.0.0") == True
    assert validate("223.783.342.873") == False
