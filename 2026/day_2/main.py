import sys

track = "roygbv"

def main():
    if len(sys.argv) != 2:
        sys.exit

    with open(sys.argv[1]) as file:
        print(get_max_distance(file.read()))

def get_distance(waypoints):
    current_position = 0
    distance = 0

    for stop in waypoints:
        next_position = track.index(stop)

        if next_position <= current_position:
            distance += len(track) - current_position + next_position
        else:
            distance += next_position - current_position

        current_position = next_position

    return distance

def get_max_distance(waypoints):
    rearranged = sorted(waypoints, key=track.index, reverse=True)

    r_count = rearranged.count("r")
    rearranged = ["r"] * r_count + [
        stop for stop in rearranged if stop != "r"
    ]

    return get_distance("".join(rearranged))

if __name__ == "__main__":
    main()