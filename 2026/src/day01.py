def get_input():
    with open("data/day01.txt") as f:
        return [int(line.strip()) for line in f]


def get_count_per_number(numbers):
    count_dict = {}
    for n in set(numbers):
        count_dict[n] = numbers.count(n)
    return count_dict


def get_top_3(dict):
    return sorted(dict.items(), key=lambda x: x[1], reverse=True)[:3]


def multiply(numbers):
    result = 1
    for n, _ in numbers:
        result *= n
    return result


def get_bottom_3(count_dict):
    return sorted(count_dict.items(), key=lambda x: x[1])[:3]


numbers = get_input()
count_dict = get_count_per_number(numbers)

# part 1
top_3 = get_top_3(count_dict)
print(multiply(top_3))

# part 2
bottom_3 = get_bottom_3(count_dict)
print(multiply(bottom_3))
