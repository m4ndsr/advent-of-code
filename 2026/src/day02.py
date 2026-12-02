def get_input():
    with open("data/day02.txt") as f:
        return f.read()


def get_distance(start, end):
    base = "roygbv"
    start_index = base.index(start)
    path = base[start_index:] + base[: start_index + 1]
    return path.index(end, 1 if start is end else 0)


def get_largest_distance(start, options):
    distances = [(o, get_distance(start, o)) for o in options]
    return max(distances, key=lambda x: x[1])[0]


def get_total_distance(start, path):
    result = 0
    for c in path:
        result += get_distance(start, c)
        start = c
    return result


def sort_by_largest_distance(start, path):
    result = ""
    options = set(path)
    while len(options) > 0:
        next = get_largest_distance(start, options)
        result += next * path.count(next)
        start = next
        options.remove(next)
    return result


path = get_input()
start = "r"

# part 1
print(get_total_distance(start, path))

# part 2
sorted_path = sort_by_largest_distance(start, path)
print(get_total_distance(start, sorted_path))
