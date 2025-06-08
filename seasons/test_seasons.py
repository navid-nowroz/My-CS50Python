from seasons import mins

def test_minutes1():
    assert mins("2023-03-12") == "Five hundred twenty-seven thousand forty minutes"
    assert mins("2022-03-12") == "One million, fifty-two thousand, six hundred forty minutes"
