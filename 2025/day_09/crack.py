with open("input.txt", "r") as f:
    lines = [tuple(map(int, l.split(","))) for l in f.read().splitlines()]


MAX_RANGE = 100_000 if f.name == "input.txt" else 20

print("N_LINES:", len(lines))
MIN_X = min(lines)[0]
MIN_Y = min(lines, key=lambda x: x[1])[1]
MAX_X = max(lines)[0]
MAX_Y = max(lines, key=lambda x: x[1])[1]


def get_corners_from_two_points(a, b):
    lower_left = min(a[0], b[0]), min(a[1], b[1])
    lower_right = max(a[0], b[0]), min(a[1], b[1])
    upper_left = min(a[0], b[0]), max(a[1], b[1])
    upper_right = max(a[0], b[0]), max(a[1], b[1])

    return sorted(
        [
            upper_left,
            upper_right,
            lower_right,
            lower_left,
        ]
    )


assert (
    get_corners_from_two_points((1, 1), (5, 5))
    == get_corners_from_two_points((5, 5), (1, 1))
    == get_corners_from_two_points((5, 1), (1, 5))
    == get_corners_from_two_points((1, 5), (5, 1))
)


def calc_area(p0, p1):
    return (abs(p0[0] - p1[0]) + 1) * (abs(p0[1] - p1[1]) + 1)


# Get optimal order:
areas = []
for i0, a in enumerate(lines):
    (x0, y0) = a
    for i1, b in enumerate(lines[i0 + 1 :]):
        (x1, y1) = b
        current_area = calc_area(a, b)
        areas.append((current_area, a, b))
areas.sort(reverse=True)


def draw_map(filter: set, symbol="#"):
    string = ""
    for y in range(MIN_Y - 1, MAX_Y + 2):
        row = ""
        for x in range(MIN_X - 1, MAX_X + 2):
            if (x, y) in filter:
                row += symbol
            else:
                row += "."
        string += row + "\n"
    print(string)


def get_circumference_from_points(points: list):
    circumference = set()
    p_prev = points
    p_next = points[1:] + points[0:1]
    for idx, (p0, p1) in enumerate(zip(p_prev, p_next)):
        x0, y0 = p0
        x1, y1 = p1

        if x0 == x1:
            start, end = sorted([y0, y1])
            for i in range(start, end + 1):
                circumference.add((x0, i))
        else:
            start, end = sorted([x0, x1])
            for i in range(start, end + 1):
                circumference.add((i, y0))
    return circumference


CIRCUMFERENCE = get_circumference_from_points(lines)
print(len(CIRCUMFERENCE))
print("CIRCUMFERENCE ACQUIRED")


print("WALK THE LINE")

# Hardcoding this for now
# INSIDE = (lines[0][0] + 1, lines[0][1] + 1)
INSIDE = (lines[0][0] - 1, lines[0][1])
print(INSIDE)
# (97804, 50389)

RIGHT = (1, 0)
LEFT = (-1, 0)
DOWN = (0, 1)
UP = (0, -1)
DIRECTION = UP
INNER_CIRCUMFERENCE = set()
# Keep your RIGHT hand on the wall
current_pos = INSIDE
while True:
    x, y = current_pos
    INNER_CIRCUMFERENCE.add((x, y))

    if DIRECTION == RIGHT:
        if (x, y + 1) not in CIRCUMFERENCE:
            current_pos = (x, y + 1)
            DIRECTION = DOWN
        elif (x + 1, y) not in CIRCUMFERENCE:
            current_pos = (x + 1, y)
            DIRECTION = RIGHT

        elif (x, y - 1) not in CIRCUMFERENCE:
            current_pos = (x, y - 1)
            DIRECTION = UP
        else:
            current_pos = (x - 1, y)
            DIRECTION = LEFT
    elif DIRECTION == UP:
        if (x + 1, y) not in CIRCUMFERENCE:
            current_pos = (x + 1, y)
            DIRECTION = RIGHT
        elif (x, y - 1) not in CIRCUMFERENCE:
            current_pos = (x, y - 1)
            DIRECTION = UP
        elif (x - 1, y) not in CIRCUMFERENCE:
            current_pos = (x - 1, y)
            DIRECTION = LEFT
        else:
            current_pos = (x, y + 1)
            DIRECTION = DOWN
    elif DIRECTION == LEFT:
        if (x, y - 1) not in CIRCUMFERENCE:
            current_pos = (x, y - 1)
            DIRECTION = UP
        elif (x - 1, y) not in CIRCUMFERENCE:
            current_pos = (x - 1, y)
            DIRECTION = LEFT
        elif (x, y + 1) not in CIRCUMFERENCE:
            current_pos = (x, y + 1)
            DIRECTION = DOWN
        else:
            current_pos = (x + 1, y)
            DIRECTION = RIGHT
    elif DIRECTION == DOWN:
        if (x - 1, y) not in CIRCUMFERENCE:
            current_pos = (x - 1, y)
            DIRECTION = LEFT
        elif (x, y + 1) not in CIRCUMFERENCE:
            current_pos = (x, y + 1)
            DIRECTION = DOWN

        elif (x + 1, y) not in CIRCUMFERENCE:
            current_pos = (x + 1, y)
            DIRECTION = RIGHT
        else:
            current_pos = (x, y - 1)
            DIRECTION = UP

    if f.name != "input.txt":
        print(current_pos)
        string = ""
        for ym in range(y - 3, y + 4):
            row = ""
            for xm in range(x - 3, x + 4):
                if (xm, ym) == (x, y):
                    row += {LEFT: "<", RIGHT: ">", UP: "^", DOWN: "v"}[DIRECTION]
                elif (xm, ym) in CIRCUMFERENCE:
                    row += "#"
                elif (xm, ym) in INNER_CIRCUMFERENCE:
                    row += "x"
                else:
                    row += "."
            string += row + "\n"
        print(string)
        print()

    if current_pos == INSIDE:
        print("circled!")

        print(current_pos)
        string = ""
        for ym in range(y - 20, y + 20):
            row = ""
            for xm in range(x - 20, x + 20):
                if (xm, ym) == (x, y):
                    row += {LEFT: "<", RIGHT: ">", UP: "^", DOWN: "v"}[DIRECTION]
                elif (xm, ym) in CIRCUMFERENCE:
                    row += "#"
                elif (xm, ym) in INNER_CIRCUMFERENCE:
                    row += "x"
                else:
                    row += "."
            string += row + "\n"
        print(string)
        print()
        break
print("Circumference:", len(CIRCUMFERENCE))
print("Trail length: ", len(INNER_CIRCUMFERENCE))
print("WALK THE LINE COMPLETED!")


if f.name == "input.txt":
    # Drew dots in matplotlib to know that this is true.
    assert (94927, 50365) in CIRCUMFERENCE
    assert (94928, 50365) in INNER_CIRCUMFERENCE


print("SOLVING PART 2:")


def walk_until_goal_or_outside(start, goal):

    (x0, y0) = start
    (x1, y1) = goal

    if x0 == x1 and y0 < y1:
        direction = DOWN
    elif x0 == x1 and y0 > y1:
        direction = UP
    elif x0 < x1 and y0 == y1:
        direction = RIGHT
    elif x0 > x1 and y0 == y1:
        direction = LEFT
    else:
        print("INVALID")
        exit()

    was_inside_wall = False
    was_inside = False
    if start in CIRCUMFERENCE:
        was_inside_wall = True

    current = start
    dd = 0
    while current != goal:

        if current in CIRCUMFERENCE:
            if was_inside_wall:
                ...
            elif was_inside:
                was_inside_wall = True
                was_inside = False
            elif not was_inside:
                # Most likely outside!
                return False

        elif current in INNER_CIRCUMFERENCE:
            if was_inside:
                ...
            elif was_inside_wall:
                # Wall -> Inside
                was_inside = True
                was_inside_wall = False
            else:
                ...
        else:
            # Just walked outside any known circumferences
            if was_inside_wall:
                # wall -> outside
                return False
            elif was_inside:
                # Inside -> Inner unknown => Safe!
                ...

        # Move
        dd += 1
        if direction == DOWN:
            current = (x0, y0 + dd)
        elif direction == UP:
            current = (x0, y0 - dd)
        elif direction == LEFT:
            current = (x0 - dd, y0)
        elif direction == RIGHT:
            current = (x0 + dd, y0)
        else:
            print("INVALID")
            exit()

    return True


current_max_area = 0
for i0, (current_area, a, b) in enumerate(areas):
    if i0 % 100 == 0:
        print("idx:", i0, "area:", current_area)

    # Get all corners
    corners = [
        (min(a[0], b[0]), min(a[1], b[1])),  # lower_left
        (max(a[0], b[0]), min(a[1], b[1])),  # lower_right
        (min(a[0], b[0]), max(a[1], b[1])),  # upper_left
        (max(a[0], b[0]), max(a[1], b[1])),  # upper_right
    ]

    if len(set(corners)) == 2:
        print("LINE!")

    lower_left = corners[0]
    lower_right = corners[1]
    upper_left = corners[2]
    upper_right = corners[3]
    # Go EAST and NORTH until point reached.

    if (
        walk_until_goal_or_outside(lower_left, lower_right)
        and walk_until_goal_or_outside(lower_left, upper_left)
        and walk_until_goal_or_outside(upper_right, lower_right)
        and walk_until_goal_or_outside(upper_right, upper_left)
    ):
        print("Part 2:", current_area)
        # CORRECT! 1543501936 (about id 49000+)
        break

    # for x, y in corners:
    #     was_inside_wall = False
    #     was_inside = False
    #     if (x, y) in CIRCUMFERENCE:
    #         was_inside_wall = True
    #         was_inside = False

    #     # GO SOUTH
    #     for directions in ()
    #     for dd in range(MAX_RANGE):
    #         current = (x, y + dd)
    #         if current in CIRCUMFERENCE:
    #             if was_inside_wall:
    #                 continue
    #             elif was_inside:
    #                 was_inside_wall = True
    #                 was_inside = False
    #             elif not was_inside:
    #                 # Most likely outside!
    #                 break
    #         elif current in INNER_CIRCUMFERENCE:
    #             if was_inside:
    #                 continue
    #             elif was_inside_wall:
    #                 # Wall -> Inside
    #                 was_inside = True
    #                 was_inside_wall = False
    #             else:
    #                 continue
    #         else:
    #             # Just walked outside any known circumferences
    #             if was_inside_wall:
    #                 # wall -> outside
    #                 break
    #             elif was_inside:
    #                 # Inside -> Inner unknown => Safe!
    #                 continue
    #     else:
    #         part_2 = current_area
    #         print("Part 2:", part_2)
    #         break

exit()

# Cx = get_circumference_from_points(corners)

# # if f.name != "input.txt":
# #     draw_map(corners, symbol="@")
# #     draw_map(Cx, symbol="@")

# if 0 == len(Cx & OUTER_CIRCUMFERENCE):
#     print("Part 2:", current_area)
#     # TOO LOW:        2264130
#     # TOO LOW:        2300760
#     # Too low:      181356840
#     # Not correct: 1301612004 (about id 54900+)
#     # CORRECT! 1543501936 (about id 49000+)
#     break


# # determine which are inside
# example = lines[0]
# for example_offset in [
#     (example[0] + 1, example[1] + 1),
#     (example[0] - 1, example[1] - 1),
#     (example[0] - 1, example[1] + 1),
#     (example[0] + 1, example[1] - 1),
# ]:
#     print("Current offset:", example_offset)
#     for dx in range(example_offset[0], MAX_X):
#         if (dx, example_offset[1]) in CIRCUMFERENCE:
#             print("INSIDE!")
#             break
#     else:
#         print("OUTSIDE!")
#     for dx in range(example_offset[0], MIN_X, -1):
#         if (dx, example_offset[1]) in CIRCUMFERENCE:
#             print("INSIDE!")
#             break
#     else:
#         print("OUTSIDE!")
#     for dy in range(example_offset[1], MAX_Y):
#         if (example_offset[0], dy) in CIRCUMFERENCE:
#             print("INSIDE!")
#             break
#     else:
#         print("OUTSIDE!")
#     for dy in range(example_offset[1], MIN_Y, -1):
#         if (example_offset[0], dy) in CIRCUMFERENCE:
#             print("INSIDE!")
#             break
#     else:
#         print("OUTSIDE!")

# if f.name != "input.txt":
#     print("CIRCUMFERENCE")
#     draw_map(CIRCUMFERENCE)


def get_corners_from_two_points(a, b):
    return [a, (a[1], b[0]), b, (b[1], a[0])]


corners = get_corners_from_two_points((1, 1), (5, 5))
C = get_circumference_from_points(corners)
print()
Cs = []
for i0, a in enumerate(lines):
    print(i0)
    (x0, y0) = a
    for i1, b in enumerate(lines[i0 + 1 :]):
        print(i1)
        (x1, y1) = b
        corners = get_corners_from_two_points(a, b)

        for cx, cy in corners:
            for dx in range(0, MAX_X):
                ...
        Cx = get_circumference_from_points(corners)
        Cs.append(C)

print("CIRCUMFERENCE OF BOXES ACQUIRED")


# print("GET OUTSIDE")
# OUTSIDE = set()
# for x in range(MIN_X - 1, MAX_X + 2):
#     print(len(OUTSIDE))
#     for y in range(MIN_Y - 1, MAX_Y + 2):
#         current = (x, y)
#         if current not in CIRCUMFERENCE:
#             OUTSIDE.add(current)
#         else:
#             break
# print("OUTSIDE ACQUIRED")

# if f.name != "input.txt":
#     draw_map(OUTSIDE)
