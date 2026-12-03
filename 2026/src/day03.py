def get_input():
    with open("data/day03.txt") as f:
        return f.read()


def parse_grid(data):
    matrix = [list(line) for line in data.splitlines()]
    trees = [
        (r, c)
        for r, row in enumerate(matrix)
        for c, cell in enumerate(row)
        if cell == "#"
    ]
    return trees


def find_squares(trees, allow_tilted=False):
    tree_set = set(trees)
    matches = set()

    for i, corner1 in enumerate(trees):
        for corner2 in trees[i + 1 :]:
            down = corner2[0] - corner1[0]
            right = corner2[1] - corner1[1]

            if not allow_tilted and down != 0:
                continue

            corner3 = (corner1[0] - right, corner1[1] + down)
            if corner3 not in tree_set:
                continue

            corner4 = (corner2[0] - right, corner2[1] + down)
            if corner4 not in tree_set:
                continue

            square = tuple(sorted((corner1, corner2, corner3, corner4)))
            matches.add(square)

    return matches


data = get_input()
trees = parse_grid(data)

# part 1
print(len(find_squares(trees)))

# part 2
print(len(find_squares(trees, allow_tilted=True)))
