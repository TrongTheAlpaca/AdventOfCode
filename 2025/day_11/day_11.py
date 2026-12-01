from collections import Counter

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

targets_to_dac = {"dac": 1}
targets_to_fft = {"fft": 1}

# devices_that_leads_to_dac = set()
# devices_that_leads_to_fft = set()


def n_ways_lookup(start, destination, allow_set):

    loop_breaker = Counter()
    banned_outputs = dict()

    if destination == "out":
        targets = {"out": 1}
    else:
        targets = {destination: 1, "out": 0}

    queue_outs = [destination]
    while queue_outs:
        current_out = queue_outs.pop(0)

        # Get all devices to points to "out"
        parents = set()
        for k, v in devices.items():
            if current_out in v:
                parents.add(k)

        for device in parents:
            # if device == "dac":
            #     print("'dac' spotted")

            # if device == "fft":
            #     print("'fft' spotted")

            if device in targets:
                # device has been handled before
                continue

            if allow_set is not None:
                if device not in allow_set:
                    continue

            n_ways_to_out = 0
            queue = [device]
            while queue:
                current = queue.pop()

                loop_breaker[current] += 1
                if current != start or current != destination:
                    if 10000 < loop_breaker[current]:
                        print("LOOP KILL:", current)
                        for k in devices:
                            if current in devices[k]:
                                if k not in banned_outputs:
                                    banned_outputs[k] = set()
                                banned_outputs[k] = banned_outputs[k] | {current}

                # if destination == "fft":
                #     if current == "dac":
                #         print("current:", current, "TARGETTED")
                #         continue

                if current in targets:
                    continue

                # Fixed rule regardless of destination
                if current == "out":
                    continue

                outputs = devices[current]

                # KILL LOOP
                if current in banned_outputs:
                    outputs -= banned_outputs[current]

                for output in outputs:

                    # if output in devices_that_leads_to_dac or output == "dac":
                    #     devices_that_leads_to_dac.add(current)
                    #     targets_to_dac

                    # if output in devices_that_leads_to_fft or output == "fft":
                    #     devices_that_leads_to_fft.add(current)

                    if allow_set is not None:
                        if output not in allow_set:
                            continue

                    if output in targets:
                        n_ways_to_out += targets[output]
                    else:
                        queue.append(output)

            # if device not in targets:
            #     targets[device] = 0
            targets[device] = n_ways_to_out
            # if device == "dac":
            #     print("DAC:", n_ways_to_out)

            # if device == "fft":
            #     print("FFT:", n_ways_to_out)

            if device == start or device == "svr":
                continue

            if device not in queue_outs:
                queue_outs.append(device)

    return targets


n_ways_to_out_0 = n_ways_lookup("svr", "out", None)
print("END 0")

allow_list0 = set(n_ways_to_out_0.keys()) | {"svr"}

n_ways_to_out_1 = n_ways_lookup("svr", "dac", allow_list0)
print("END 1")

allow_list1 = set(n_ways_to_out_1.keys()) | {"svr"}

n_ways_to_out_2 = n_ways_lookup("svr", "fft", allow_list1)
print("END 2")
# n_ways_to_out_4 = n_ways_lookup("dac", "fft")
# print("END 4")

n_ways_to_out_3 = n_ways_lookup("fft", "dac", allow_list0)
print("END 3")

allow_list3 = set(n_ways_to_out_3.keys()) | {"svr"}


print(
    "N0:",
    [n_ways_to_out_0["svr"], n_ways_to_out_0["fft"], n_ways_to_out_0["dac"]],
)

print(
    "N2:",
    [n_ways_to_out_2["svr"], n_ways_to_out_2["fft"]],
)

print(
    "N3:",
    n_ways_to_out_3["fft"],
    n_ways_to_out_3["dac"],
)


part_2 = n_ways_to_out_2["svr"] * n_ways_to_out_3["fft"] * n_ways_to_out_0["dac"]
print("part_2:", part_2)
exit()

print("dac" in devices_that_leads_to_fft)
print("fft" in devices_that_leads_to_dac)


print("svr:", targets["svr"])
print("fft:", targets["fft"])
print("dac:", targets["dac"])


# Part 2:
# Too low: 4201
# Too low: 8402
# Too low: 108571337165
# CORRECT: 331468292364745

common_devices = devices_that_leads_to_fft | devices_that_leads_to_dac
common_devices |= {"svr", "dac", "fft"}

print("XX:", "dac" in common_devices)

start = "svr"
queue = [(start, targets["svr"], frozenset({start}))]
while queue:
    device, n_ways, trail = queue.pop()
    print("current:", device)

    if device == "dac":
        if "dac" in trail and "fft" in trail:
            part_2 += n_ways
        else:
            print("DOH")
        continue

    outputs = devices[device]
    for output in outputs:
        if output not in trail and device in common_devices:
            new_trail = trail | {output}
            new_n_ways = targets[output]
            queue.append((output, new_n_ways, new_trail))

print("Part 1:", part_1)
print("Part 2:", part_2)


if f.name == "test_0.txt":
    # assert part_1 == 5
    assert part_2 == 2

# elif f.name == "input.txt":
#     assert part_1 == 428
# assert part_2 == 0
