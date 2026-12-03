
def main():
    grid = load_map("./assets/input.txt")
    squares = count_squares(grid)

    print(f"Squares found: {squares}")


def load_map(path):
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


if __name__ == "__main__":
    main()
