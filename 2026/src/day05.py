def get_input():
    with open("data/day05.txt") as f:
        return f.read().split(" ")


def apply(current, option):
    action = option.strip().removeprefix("[").removesuffix("]")
    if action == "oct":
        return int(format(current, "o"))
    if action == "bksp":
        return current // 10 if current >= 10 else 0
    if "->" in action:
        target, replacement = action.split("->")
        return int(str(current).replace(target, replacement))
    if action.startswith("*"):
        return current * int(action[1:])
    if action.startswith("/"):
        return current // int(action[1:])
    return int(str(current) + action)


def get_next_numbers(numbers, options):
    return {apply(number, option) for number in numbers for option in options}


data = get_input()

# part 1
all_numbers = {0}
for _ in range(3):
    all_numbers.update(get_next_numbers(all_numbers, data))
print(sum(all_numbers))

# part 2
presses = 0
all_numbers = {0}
new_numbers = {0}
while True:
    next_numbers = {n for n in get_next_numbers(new_numbers, data) if len(str(n)) <= 4}
    new_numbers = next_numbers - all_numbers
    if not new_numbers:
        break
    all_numbers.update(new_numbers)
    presses += 1
print(sum(all_numbers))
