with open("input.txt", "r") as f:
    lines = f.read().splitlines()

devices = {}
for line in lines:
    head, tail = line.split(": ")
    parts = frozenset(tail.split(" "))
    devices[head] = parts

print("n_devices:", len(devices))

part_1 = 0
part_2 = 0

targets = {"out": 1}

devices_that_leads_to_dac = set()
devices_that_leads_to_fft = set()

queue_outs = ["out"]
while queue_outs:
    current_out = queue_outs.pop(0)

    # Get all devices to points to "out"
    parents = set()
    for k, v in devices.items():
        if current_out in v:
            parents.add(k)

    for device in parents:
        if device == "dac":
            print("'dac' spotted")

        if device == "fft":
            print("'fft' spotted")

        n_ways_to_out = 0
        queue = [device]
        while queue:
            current = queue.pop(0)
            outputs = devices[current]
            for output in outputs:

                if output in devices_that_leads_to_dac or output == "dac":
                    devices_that_leads_to_dac.add(current)
                if output in devices_that_leads_to_fft or output == "fft":
                    devices_that_leads_to_fft.add(current)

                if output in targets:
                    n_ways_to_out += targets[output]
                else:
                    queue.append(output)
                    n_ways_to_out += 1

        # if device not in targets:
        #     targets[device] = 0
        targets[device] = n_ways_to_out
        if device == "dac":
            print("DAC:", n_ways_to_out)

        if device == "fft":
            print("FFT:", n_ways_to_out)

        if device == "svr":
            continue

        if device not in queue_outs:
            queue_outs.append(device)

# print("you:", targets["you"])

print("dac" in devices_that_leads_to_fft)
print("fft" in devices_that_leads_to_dac)

common_devices = devices_that_leads_to_fft & devices_that_leads_to_dac

print("svr:", targets["svr"])
print("fft:", targets["fft"])
print("dac:", targets["dac"])


# Part 2:
# Too low: 4201

# queue = [(start, start)]
# valid_ends = {"out"}
# exhausted = set()
# while queue:

#     device, trail = queue.pop(0)
#     # print(device)

#     outputs = devices[device]
#     for output in outputs:

#         if output in valid_ends:
#             print("GOAL:", trail[-40:])
#             if "fft" in trail and "dac" in trail:
#                 part_2 += 1
#             continue
#         elif output in exhausted:
#             continue

#         elif output not in trail:
#             new_trail = f"{trail}_{output}"
#             queue.append((output, new_trail))

#     if device not in exhausted:
#         exhausted.add(device)
#         print(len(exhausted))

print("Part 1:", part_1)
print("Part 2:", part_2)


if f.name == "test_0.txt":
    # assert part_1 == 5
    assert part_2 == 2

# elif f.name == "input.txt":
#     assert part_1 == 428
# assert part_2 == 0
