#Importing stuffs
from plates import is_valid


#length test
def test_length():
    assert is_valid("H") == False
    assert is_valid("HHGHTTU") == False
    assert is_valid("HI") == True
    assert is_valid("Hell22") == True
    assert is_valid("") == False


#character test
def test_character():
    assert is_valid("H2222") == False
    assert is_valid("2222") == False
    assert is_valid("") == False
    assert is_valid("HI022") == False


#psp test
def test_psp():
    assert is_valid("HI,") == False
    assert is_valid("Yo.") == False
    assert is_valid("Whats22 ") == False



#Mixture test
def test_mix():
    assert is_valid("YObro2") == True
    assert is_valid("Y2ube") == False

#Num place test
def test_numP():
    assert is_valid("22yout") == False
    assert is_valid("You022") == False
    assert is_valid("You22t") == False
    assert is_valid("You222") == True


