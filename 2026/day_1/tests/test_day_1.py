from day_1 import (
    get_top_3_ids, 
    get_bottom_3_ids, 
    get_values_from_file
)

def test_get_top_3_ids():
    test_values = get_values_from_file("./assets/test_num.txt")
    assert sorted(get_top_3_ids(test_values)) == [43, 57, 76]

def test_get_bottom_3_ids():
    test_values = get_values_from_file("./assets/test_num.txt")
    assert sorted(get_bottom_3_ids(test_values)) == [45, 55, 78]