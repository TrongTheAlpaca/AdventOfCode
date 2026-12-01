import itertools

# (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}

with open("input.txt", "r") as f:

    tasks = []

    for line in f.read().splitlines():
        l = line.split(" ")
        buttons, cost = (l[1:-1], l[-1])

        button_tuples = [
            tuple(eval(b.replace("(", "[").replace(")", "]"))) for b in buttons
        ]

        cost_tuple = tuple(eval(cost.replace("{", "[").replace("}", "]")))

        tasks.append((button_tuples, cost_tuple))


max_n_buttons = len(max(tasks, key=lambda x: len(x[0]))[0])

for task in tasks:
    buttons, goal = task
    max_n_presses_per_button = [float("inf")] * len(buttons)

    for idx, voltage in enumerate(goal):
        for button_idx, button in enumerate(buttons):
            if idx in button:
                max_n_presses_per_button[button_idx] = min(
                    max_n_presses_per_button[button_idx], voltage
                )

    current_presses = [0] * len(buttons)

    start = max(goal)
    n_press_left = start
    current_idx = 0
    while 0 < n_press_left:
        current_max_press = max_n_presses_per_button[current_idx]
        if n_press_left <= current_max_press:
            current_presses[current_idx] = n_press_left
            n_press_left = 0
        else:
            current_presses[current_idx] = current_max_press
            n_press_left -= current_max_press

    C = max(goal)
    is_solved = False
    while not is_solved:
        current_goal = list(goal)
        for button_idx, button in enumerate(buttons):

            for voltage_idx in range(len(goal)):
                current_goal[voltage_idx] -= current_presses[button_idx]

            if any([g < 0 for g in current_goal]):
                break

        else:
            if all([g == 0 for g in current_goal]):
                is_solved = True
            else:
                # proceed numbers
                for i in range(len(current_goal) - 1, 0, -1):
                    if current_goal[i] == 0:
                        continue
                    else:
                        current_goal[i] -= 1
                # if not possible
                # cranck C

    print()

    for a in range(0, 7):
        for b in range(0, 7):
            for c in range(0, 7):

                print()

shortest_n_presses = []
for task in tasks:
    buttons, goal = task
    print()
    print("buttons:", buttons)
    print("goal:", goal)

    goal_order_help = sorted([(g, i) for i, g in enumerate(goal)], reverse=True)
    goal_order = list(map(lambda x: x[1], goal_order_help))

    for goal_idx in goal_order:
        print(goal_idx)

        relevant_buttons = [b for b in buttons if goal_idx in b]
        print()

# part_1 = sum(shortest_n_presses)
part_2 = 0

# print("Part 1:", part_1)  # 524
print("Part 2:", part_2)

if False:
    if f.name == "input.txt":
        assert part_1 == 524
        assert part_2 == 0
    elif f.name == "test_0.txt":
        assert part_1 == 7
        assert part_2 == 33
