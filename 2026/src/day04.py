def get_input():
    with open("data/day04.txt") as f:
        return [x.strip() for x in f]


def has_conflict(row, min_interactions):
    bucket = [None] * min_interactions
    for i, interaction in enumerate(row):
        if interaction == "?":
            continue
        if bucket[i % min_interactions] is None:
            bucket[i % min_interactions] = interaction
        else:
            if bucket[i % min_interactions] != interaction:
                return True
    return False


def get_min_interactions(row):
    min_interactions = 1
    conflict = True

    while conflict:
        conflict = has_conflict(row, min_interactions)
        if conflict:
            min_interactions += 1

    return min_interactions


data = get_input()

# part 1
total_interactions = 0
for row in data:
    min_interactions = get_min_interactions(row)
    total_interactions += min_interactions
print(total_interactions)

# part 2
row = "".join(data)
min_interactions = get_min_interactions(row)
print(min_interactions)
