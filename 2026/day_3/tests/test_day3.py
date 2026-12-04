from main import count_squares, load_square_map, load_map,count_rotated_squares

# Small maps that contain one square
def test_count_squares_returns_1_1():
    assert count_squares(load_square_map("./assets/tree_1.txt")) == 1

def test_count_squares_returns_1_2():
    assert count_squares(load_square_map("./assets/tree_2.txt")) == 1

def test_count_squares_returns_1_3():
    assert count_squares(load_square_map("./assets/tree_3.txt")) == 1

def test_count_squares_returns_1_4():
    assert count_squares(load_square_map("./assets/tree_4.txt")) == 1

# Maps that contain two squares
def test_count_squares_returns_2_1():
    assert count_squares(load_square_map("./assets/tree_5.txt")) == 2

def test_count_squares_returns_2_2():
    assert count_squares(load_square_map("./assets/tree_6.txt")) == 2

def test_count_squares_returns_2_3():
    assert count_squares(load_square_map("./assets/tree_7.txt")) == 2

def test_count_squares_returns_2_4():
    assert count_squares(load_square_map("./assets/tree_8.txt")) == 2

# Large maps
def test_count_squares_returns_2_1():
    assert count_squares(load_square_map("./assets/tree_9.txt")) == 5

def test_count_squares_returns_2_2():
    assert count_squares(load_square_map("./assets/tree_10.txt")) == 30

# Single Rotated Sqaures
def test_count_rotated_squares_returns_1_1():
    assert count_rotated_squares(load_map("./assets/tree_rot_1.txt")) == 1

def test_count_rotated_squares_returns_1_2():
    assert count_rotated_squares(load_map("./assets/tree_rot_2.txt")) == 1

def test_count_rotated_squares_returns_1_3():
    assert count_rotated_squares(load_map("./assets/tree_rot_3.txt")) == 1

# Medium Rotated Squares
def test_count_rotated_squares_returns_5():
    assert count_rotated_squares(load_map("./assets/tree_rot_5.txt")) == 5

def test_count_rotated_squares_returns_6():
    assert count_rotated_squares(load_map("./assets/tree_rot_4.txt")) == 6

def test_count_rotated_squares_returns_196():
    assert count_rotated_squares(load_map("./assets/tree_rot_6.txt")) == 196