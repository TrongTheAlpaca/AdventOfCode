with open("test_1.txt", "r") as f:
    lines = f.read().splitlines()

devices = {}
for line in lines:
    head, tail = line.split(": ")
    parts = frozenset(tail.split(" "))
    devices[head] = parts

print("n_devices:", len(devices))

part_1 = 0
part_2 = 0

targets = {"out": 0}

start = "svr"
queue = [(start, start)]
valid_ends = {"out"}
exhausted = set()
while queue:

    device, trail = queue.pop(0)
    # print(device)

    outputs = devices[device]
    for output in outputs:

        if output in valid_ends:
            print("GOAL:", trail[-40:])
            if "fft" in trail and "dac" in trail:
                part_2 += 1
            continue
        elif output in exhausted:
            continue

        elif output not in trail:
            new_trail = f"{trail}_{output}"
            queue.append((output, new_trail))

    if device not in exhausted:
        exhausted.add(device)
        print(len(exhausted))

print("Part 1:", part_1)
print("Part 2:", part_2)


if f.name == "test_0.txt":
    # assert part_1 == 5
    assert part_2 == 2

# elif f.name == "input.txt":
#     assert part_1 == 428
# assert part_2 == 0
