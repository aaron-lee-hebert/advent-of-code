from collections import Counter
from math import prod
import sys

def main():
    if len(sys.argv) != 3:
        sys.exit()

    values = get_values_from_file(sys.argv[1])

    if sys.argv[2] == "h":
        print(prod(get_top_3_ids(values)))
    else:
        print(prod(get_bottom_3_ids(values)))

def get_values_from_file(file_path):
    with open(file_path) as file:
        return [int(line.strip()) for line in file]

def get_top_3_ids(values):
    counts = Counter(values)
    top_3 = counts.most_common(3)
    return sorted([value for value, count in top_3])

def get_bottom_3_ids(values):
    counts = Counter(values)
    bottom_3 = counts.most_common()[:-4:-1]
    return sorted([value for value, count in bottom_3])

if __name__ == "__main__":
    main()