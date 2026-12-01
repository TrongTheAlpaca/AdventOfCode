with open("input.txt", "r") as f:
    lines = f.read().splitlines()

devices = {}
for line in lines:
    head, tail = line.split(": ")
    parts = frozenset(tail.split(" "))
    devices[head] = parts


part_1 = 0
part_2 = 0

start = "you"
queue = [(start, frozenset({start}))]
while queue:
    device, trail = queue.pop()
    print("current:", device)

    if device == "out":
        part_1 += 1
        continue

    outputs = devices[device]
    for output in outputs:
        if output not in trail:
            new_trail = trail | {output}
            queue.append((output, new_trail))


print("Part 1:", part_1)
print("Part 2:", part_2)


if f.name == "test_0.txt":
    assert part_1 == 5
    # assert part_2 == 2

elif f.name == "input.txt":
    assert part_1 == 428
    # assert part_2 == 0
