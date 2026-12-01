with open("input.txt", "r") as f:
    lines = [tuple(map(int, l.split(","))) for l in f.read().splitlines()]

MAX_RANGE = 100_000 if f.name == "input.txt" else 20

print("N_LINES:", len(lines))
MIN_X = min(lines)[0]
MIN_Y = min(lines, key=lambda x: x[1])[1]
MAX_X = max(lines)[0]
MAX_Y = max(lines, key=lambda x: x[1])[1]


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
# print("circumference:", circumference)
print("CIRCUMFERENCE ACQUIRED")


# determine which are inside
example = lines[0]
for example_offset in [
    (example[0] + 1, example[1] + 1),
    (example[0] - 1, example[1] - 1),
    (example[0] - 1, example[1] + 1),
    (example[0] + 1, example[1] - 1),
]:
    print("Current offset:", example_offset)
    for dx in range(example_offset[0], MAX_X):
        if (dx, example_offset[1]) in CIRCUMFERENCE:
            print("INSIDE!")
            break
    else:
        print("OUTSIDE!")
    for dx in range(example_offset[0], MIN_X, -1):
        if (dx, example_offset[1]) in CIRCUMFERENCE:
            print("INSIDE!")
            break
    else:
        print("OUTSIDE!")
    for dy in range(example_offset[1], MAX_Y):
        if (example_offset[0], dy) in CIRCUMFERENCE:
            print("INSIDE!")
            break
    else:
        print("OUTSIDE!")
    for dy in range(example_offset[1], MIN_Y, -1):
        if (example_offset[0], dy) in CIRCUMFERENCE:
            print("INSIDE!")
            break
    else:
        print("OUTSIDE!")

if f.name != "input.txt":
    print("CIRCUMFERENCE")
    draw_map(CIRCUMFERENCE)

print("START: FLOOD")
if f.name == "test_0.txt":
    INSIDE = (lines[0][0] + 1, lines[0][1] + 1)
else:
    INSIDE = (lines[0][0] + 1, lines[0][1] + 1)
queue = {INSIDE}
AREA = CIRCUMFERENCE.copy()
STEPS = 10000000000
while queue and 0 < STEPS:
    x, y = queue.pop()
    STEPS -= 1
    if STEPS % 100000 == 0:
        print(STEPS)

    # Draw subset of map
    # if STEPS % 5 == 0:
    #     print((x, y))
    #     string = ""
    #     for ym in range(y - 3, y + 4):
    #         row = ""
    #         for xm in range(x - 3, x + 4):
    #             if (xm, ym) == (x, y):
    #                 row += "@"
    #             elif (xm, ym) in CIRCUMFERENCE:
    #                 row += "#"
    #             elif (xm, ym) in AREA:
    #                 row += "x"
    #             else:
    #                 row += "."
    #         string += row + "\n"
    #     print(string)
    #     print()

    for dx, dy in [(1, 0), (0, -1), (0, 1), (-1, 0)]:
        cur = (x + dx, y + dy)
        if cur in queue:
            continue
        if cur in CIRCUMFERENCE:
            # print("WALL HIT!")
            continue
        if cur not in AREA:
            queue.add(cur)
            AREA.add(cur)

if f.name != "input.txt":
    print("MAP AREA")
    draw_map(AREA, symbol="@")

exit()
print("END: FLOOD")


# print("GET CIRCUMFERENCE OF BOXES")


def get_corners_from_two_points(a, b):
    return [a, (a[1], b[0]), b, (b[1], a[0])]


# corners = get_corners_from_two_points((1, 1), (5, 5))
# C = get_circumference_from_points(corners)
# print()
# Cs = []
# for i0, a in enumerate(lines):
#     print(i0)
#     (x0, y0) = a
#     for i1, b in enumerate(lines[i0 + 1 :]):
#         print(i1)
#         (x1, y1) = b
#         corners = get_corners_from_two_points(a, b)

#         for cx, cy in corners:
#             for dx in range(0, MAX_X):
#                 ...
#         Cx = get_circumference_from_points(corners)
#         Cs.append(C)

# print("CIRCUMFERENCE OF BOXES ACQUIRED")


print("GET OUTSIDE")
OUTSIDE = set()
for x in range(MIN_X - 1, MAX_X + 2):
    print(len(OUTSIDE))
    for y in range(MIN_Y - 1, MAX_Y + 2):
        current = (x, y)
        if current not in CIRCUMFERENCE:
            OUTSIDE.add(current)
        else:
            break
print("OUTSIDE ACQUIRED")

if f.name != "input.txt":
    draw_map(OUTSIDE)
