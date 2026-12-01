with open("input.txt", "r") as f:
    lines = [tuple(map(int, l.split(","))) for l in f.read().splitlines()]

MAX_RANGE = 100_000 if f.name == "input.txt" else 20

print("N_LINES:", len(lines))
MIN_X = min(lines)[0]
MIN_Y = min(lines, key=lambda x: x[1])[1]
MAX_X = max(lines)[0]
MAX_Y = max(lines, key=lambda x: x[1])[1]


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
        # print(a, "x", b, "=", area)

areas.sort(reverse=True)

part_1 = areas[0][0]
print("Part 1:", part_1)

print("GET CIRCUMFERENCE")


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
INSIDE = (lines[0][0] + 1, lines[0][1] - 1)
RIGHT = (1, 0)
LEFT = (-1, 0)
DOWN = (0, 1)
UP = (0, -1)
DIRECTION = RIGHT
OUTER_CIRCUMFERENCE = set()
# Keep your RIGHT hand on the wall
current_pos = INSIDE
while True:
    x, y = current_pos
    OUTER_CIRCUMFERENCE.add((x, y))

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
                elif (xm, ym) in OUTER_CIRCUMFERENCE:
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
                elif (xm, ym) in OUTER_CIRCUMFERENCE:
                    row += "x"
                else:
                    row += "."
            string += row + "\n"
        print(string)
        print()
        break
print("Circumference:", len(CIRCUMFERENCE))
print("Trail length: ", len(OUTER_CIRCUMFERENCE))
print("WALK THE LINE COMPLETED!")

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

    lower_left = min(a[0], b[0]), min(a[1], b[1])
    lower_right = max(a[0], b[0]), min(a[1], b[1])
    upper_left = min(a[0], b[0]), max(a[1], b[1])
    upper_right = max(a[0], b[0]), max(a[1], b[1])

    return [
        upper_left,
        upper_right,
        lower_right,
        lower_left,
    ]


print("SOLVING PART 2:")

current_max_area = 0
# for i0, (current_area, a, b) in enumerate(areas[110000:]):
for i0, (current_area, a, b) in enumerate(areas):
    if i0 % 100 == 0:
        print("idx:", i0, "area:", current_area)

    corners = get_corners_from_two_points(a, b)
    Cx = get_circumference_from_points(corners)

    # if f.name != "input.txt":
    #     draw_map(corners, symbol="@")
    #     draw_map(Cx, symbol="@")

    if 0 == len(Cx & OUTER_CIRCUMFERENCE):
        print("Part 2:", current_area)
        # TOO LOW: 2264130
        # TOO LOW: 2300760
        # Too low: 181356840
        #          181331360
        #         1543501936
        break


exit()

Cs = []
current_max_area = 0
for i0, a in enumerate(lines):
    print(i0)
    (x0, y0) = a
    for i1, b in enumerate(lines[i0 + 1 :]):
        # print(i1)
        (x1, y1) = b

        current_area = calc_area(a, b)
        if current_area < current_max_area:
            continue

        corners = get_corners_from_two_points(a, b)
        Cx = get_circumference_from_points(corners)

        if f.name != "input.txt":
            draw_map(corners, symbol="@")
            draw_map(Cx, symbol="@")

        if 0 < len(Cx & OUTER_CIRCUMFERENCE):
            # print("CUT")
            ...
        else:
            current_max_area = current_area

print("CIRCUMFERENCE OF BOXES ACQUIRED")

print("Part 2:", max(Cs))
exit()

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
