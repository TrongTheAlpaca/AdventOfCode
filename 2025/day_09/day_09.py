with open("test_0.txt", "r") as f:
    lines = [tuple(map(int, l.split(","))) for l in f.read().splitlines()]


def draw_map():
    string = ""
    for y in range(9):
        row = ""
        for x in range(15):
            row += "." if (x, y) not in lines else "#"
        string += row + "\n"
    print(string)


def draw_map_order():
    m = [["." for x in range(15)] for y in range(9)]
    current_i = 1
    for x, y in lines:
        m[y][x] = str(current_i)
        current_i += 1
    print("\n".join("".join(row) for row in m))


def calc_area(p0, p1):
    assert (abs(p0[0] - p1[0]) + 1) != 2
    assert (abs(p0[1] - p1[1]) + 1) != 2
    return (abs(p0[0] - p1[0]) + 1) * (abs(p0[1] - p1[1]) + 1)


assert calc_area((2, 5), (9, 7)) == 24
assert calc_area((7, 1), (11, 7)) == 35
assert calc_area((7, 3), (2, 3)) == 6
assert calc_area((2, 5), (11, 1)) == 50

part_1 = 0
part_2 = 0

areas = []
for i0, a in enumerate(lines):
    (x0, y0) = a
    for i1, b in enumerate(lines[i0 + 1 :]):
        (x1, y1) = b
        area = calc_area(a, b)
        areas.append(area)
        # print(a, "x", b, "=", area)

part_1 = max(areas)

draw_map_order()

print("Part 1:", part_1)  # 4740155680
print("Part 2:", part_2)


RUN_TESTS = True
if RUN_TESTS:
    if f.name == "input.txt":
        assert part_1 == 4740155680
        # assert part_2 == 0
    elif f.name == "test_0.txt":
        assert part_1 == 50
        # assert part_2 == 0
