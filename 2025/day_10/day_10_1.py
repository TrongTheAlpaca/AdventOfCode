import itertools

with open("input.txt", "r") as f:

    tasks = []

    for line in f.read().splitlines():
        l = line.split(" ")
        target, buttons, cost = (l[0][1:-1], l[1:-1], l[-1])
        target_binary = int(target.replace(".", "0").replace("#", "1"), base=2)

        button_tuples = [eval(b) for b in buttons]

        button_binaries = []
        for button in buttons:
            bb = list(map(int, button[1:-1].split(",")))

            lst = [0] * len(target)
            for idx in bb:
                lst[idx] = 1
            button_binary = int("".join(map(str, lst)), base=2)
            button_binaries.append(button_binary)
        print(
            bin(target_binary),
            list(map(lambda x: f"{x:05b}", button_binaries)),
            cost,
        )

        tasks.append((target_binary, button_binaries, cost))


shortest_n_presses = []
for task in tasks:
    target, buttons, cost = task

    current_level = 1
    answer_found = False
    while not answer_found:

        indices = list(range(len(buttons)))
        permutations = [p for p in itertools.product(indices, repeat=current_level)]

        for press_order in permutations:
            current = 0
            for press_idx in press_order:
                current ^= buttons[press_idx]

            if current == target:
                print("GOAL!")
                print(press_order)
                print("n_presses:", len(press_order))
                shortest_n_presses.append(len(press_order))
                answer_found = True
                break
        current_level += 1


print(shortest_n_presses)
part_1 = sum(shortest_n_presses)
part_2 = 0

print("Part 1:", part_1)  # 524
print("Part 2:", part_2)

if False:
    if f.name == "input.txt":
        assert part_1 == 524
        assert part_2 == 0
    elif f.name == "test_0.txt":
        assert part_1 == 7
        assert part_2 == 33
