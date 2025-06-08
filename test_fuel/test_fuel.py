#Importing file and pytest
from fuel import convert, gauge
import pytest


#Testing Convert
def test_Convert():
    assert convert("1/4") == 25
    assert convert("1/3") == 33
    assert convert("0/4") == 0
    assert convert ("34/50") == 68
    assert convert("2/3") == 67
    assert convert("49/50") == 98
    assert convert("92/100") == 92
    assert convert("2/2") == 100
    assert convert("100/100") == 100


#Testing Convert ValueError
def test_convert_Value():
    with pytest.raises(ValueError):
        convert("Cat/Dog")
        convert("2/cat")
        convert("D2/dog")
        convert("Dog/22")


#Testing Convert ValuError by range
def test_Convert_value_range():
    with pytest.raises(ValueError):
        convert("22/11")
        convert("36/1")
        convert("5/3")


#Testing Convert ZeroDivisionError
def test_convert_zeroerror():
    with pytest.raises(ZeroDivisionError):
        convert("0/0")
        convert("100/0")
        convert("25/0")


#Testing Gauge E
def test_gauge_E():
    assert gauge(1) == "E"
    assert gauge(0) == "E"


#Testing Gauge F
def test_gauge_F():
    assert gauge(99) == "F"
    assert gauge(100) == "F"


#Testing Gauge Percentage
def test_gauge_percentage():
    assert gauge(5) == "5%"
    assert gauge(2) == "2%"
    assert gauge(98) == "98%"
    assert gauge(45) == "45%"
