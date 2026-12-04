from itertools import combinations

def main():
    trees = load_map("./assets/input.txt")
    result = count_rotated_squares(trees)

    print(f"Squares found: {result}")

def load_map(path):
    trees = set()

    with open(path) as file:
        for row, line in enumerate(file):
            for col, value in enumerate(line.strip()):
                if value == "#":
                    trees.add((row, col))

    return trees

def load_square_map(path):
    with open(path) as file:
        return [line.strip() for line in file if line.strip()]


def count_squares(grid):
    count = 0
    rows = len(grid)
    cols = len(grid[0])

    for row in range(rows):
        for left in range(cols):
            if grid[row][left] != "#":
                continue

            for right in range(left + 1, cols):
                if grid[row][right] != "#":
                    continue

                side = right - left
                bottom = row + side

                if bottom >= rows:
                    continue

                if grid[bottom][left] == "#" and grid[bottom][right] == "#":
                    count += 1

    return count

def count_rotated_squares(trees):
    count = 0

    for a, b in combinations(trees, 2):
        dx = b[0] - a[0]
        dy = b[1] - a[1]

        # Try both 90-degree rotations.
        for offset in [(-dy, dx), (dy, -dx)]:
            c = (a[0] + offset[0], a[1] + offset[1])
            d = (b[0] + offset[0], b[1] + offset[1])

            if c in trees and d in trees:
                count += 1

    # Each square is discovered once for each of its four sides.
    return count // 4

if __name__ == "__main__":
    main()
