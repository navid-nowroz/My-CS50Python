import twttr

def test_wvow():
    assert twttr.shorten("I love you.") == " lv y."
    assert twttr.shorten("Twitter") == "Twttr"
    assert twttr.shorten("Okey") == "ky"


def test_numbers():
    assert twttr.shorten("Gn8") == "Gn8"
    assert twttr.shorten("0178") == "0178"
