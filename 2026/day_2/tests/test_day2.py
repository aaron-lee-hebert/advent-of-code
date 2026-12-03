from main import get_distance, get_max_distance

def test_obbvb():
    assert get_distance("obbvb") == 16

def test_vbgyor():
    assert get_distance("vbgyor") == 30

def test_roygbv():
    assert get_distance("roygbv") == 11

def test_vvvvvv():
    assert get_distance("vvvvvv") == 35

def test_get_max_distance_1():
    assert get_max_distance("groovyyoyo") == 55

def test_get_max_distance_2():
    assert get_max_distance("roygbvroygbvroygbv") == 103

def test_get_max_distance_3():
    assert get_max_distance("vrvbvg") == 33