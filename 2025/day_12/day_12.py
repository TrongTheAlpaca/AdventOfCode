with open("test_0.txt", "r") as f:
    parts = f.read().split("\n\n")


def draw_space(width, height, symbol_map: dict[str, set], else_symbol: str = "."):
    rows = ""
    for y in range(height):
        row = ""
        for x in range(width):
            for symbol, region in symbol_map.items():
                if (x, y) in region:
                    row += symbol
                    break
            else:
                row += else_symbol
        rows += row + "\n"
    print(rows)


def calc_space_efficiency(space: set, width, height):
    """Better score if fewer isolated space."""
    n_islands = 0
    visited = set()
    while space:
        current = space.pop()
        n_islands += 1

        queue = [current]
        while queue:
            (x, y) = queue.pop()

            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                x2, y2 = (x + dx, y + dy)
                if (
                    (x2, y2) in space
                    and (x2, y2) not in visited
                    and (0 <= x2 < width and 0 <= y2 < height)
                ):
                    queue.append((x2, y2))
                    visited.add((x2, y2))

        space -= visited

    return n_islands


all_gift_variants_str = []
all_gift_variants = []

gifts = parts[:-1]
for gift in gifts:

    gift_variants = []
    g = gift.split("\n")[1:]

    # rotate
    g_cws = [g]

    current_g = g.copy()
    for rotation in range(3):
        g_cw = []
        for x in range(len(current_g[0])):
            row = []
            for y in range(len(current_g) - 1, -1, -1):
                row.append(current_g[y][x])
            g_cw.append("".join(row))
        g_cws.append(g_cw)
        current_g = g_cw.copy()

    # flip
    g_flipped = [["".join(reversed(r)) for r in g] for g in g_cws]
    gift_variants = g_cws + g_flipped

    all_gift_variants_str.append(gift_variants)

    print("Current gift:")
    print("\n".join(g))
    print("\nAll variants:")
    for i, v in enumerate(gift_variants):
        print(f"{i})")
        print("\n".join(v))
        print()
    print()

    # Convert to set
    gift_coords = []
    for gv in gift_variants:
        current_set = set()
        for y in range(len(gv)):
            for x in range(len(gv[0])):
                if gv[y][x] == "#":
                    current_set.add((x, y))
        gift_coords.append(current_set)

    all_gift_variants.append(gift_coords)

print("VERIFY")
for g_idx, gift_variants in enumerate(all_gift_variants):
    for v_idx, gift_variant in enumerate(gift_variants):

        gift_str = ""
        for y in range(len(gv)):
            for x in range(len(gv[0])):
                if (x, y) in gift_variant:
                    gift_str += "#"
                else:
                    gift_str += "."
            gift_str += "\n"
        gift_str = gift_str[:-1]
        print("COMPARING:\n")
        print(gift_str)

        print("\nVS\n")

        print("\n".join(all_gift_variants_str[g_idx][v_idx]))
        print()


tasks = parts[-1].splitlines()

print(gifts)
print(tasks)

for task_idx, task in enumerate(tasks):
    region, n_gifts = task.split(": ")
    w, h = map(int, region.split("x"))
    n_gifts = list(map(int, n_gifts.split(" ")))

    space_set = set()
    for y in range(h):
        for x in range(w):
            space_set.add((x, y))

    # Draw map
    rows = ""
    for y in range(h):
        row = ""
        for x in range(w):
            if (x, y) in space_set:
                row += "."
        rows += row + "\n"

    print(f"Task #{task_idx}")
    print(f"{w} x {h}")
    print(rows)
    print(n_gifts)

    gift_place_order = []

    # For each piece variant:
    # 1. Try all pieces part of the task.
    # 2. If no pieces fit, continue loop
    # 3. If pieces fit, pick optimal piece.
    while 0 < sum(n_gifts):
        relevant_gift_sets = []
        for gift_idx, n_gift in enumerate(n_gifts):
            if 0 < n_gift:
                relevant_gift_sets.append((gift_idx, all_gift_variants[gift_idx]))

        gift_variants_that_fits = []
        for gift_idx, gift_sets in relevant_gift_sets:
            for variant_idx, variant in enumerate(gift_sets):

                for y in range(h - 2):
                    for x in range(w - 2):

                        variant_with_offset = set(
                            (vx + x, vy + y) for vx, vy in variant
                        )

                        # print("Testing variant:")
                        # draw_space(w, h, {"G": variant_with_offset})

                        gift_size = len(variant_with_offset)

                        does_fit = len(space_set & variant_with_offset) == gift_size
                        if does_fit:
                            n_isolated_space = calc_space_efficiency(
                                space_set - variant_with_offset, w, h
                            )
                            gift_variants_that_fits.append(
                                (n_isolated_space, (x, y), gift_idx, variant_idx)
                            )

        if len(gift_variants_that_fits) == 0:
            break

        gift_variants_that_fits.sort()

        n_isolated_space, offset, picked_gift_idx, picked_gift_variant_idx = (
            gift_variants_that_fits[0]
        )

        n_gifts[picked_gift_idx] -= 1
        picked_variant_shape = all_gift_variants[picked_gift_idx][
            picked_gift_variant_idx
        ]
        picked_variant_with_offset = set(
            (vx + offset[0], vy + offset[1]) for vx, vy in picked_variant_shape
        )
        space_set -= picked_variant_with_offset
        gift_place_order.append((picked_gift_idx, picked_variant_with_offset))

        print("Fitting gift found, adding it space:")
        draw_space(w, h, {"S": picked_variant_with_offset})
        print()

    if sum(n_gifts) == 0:
        print("ALL GIFTS FIT!")
        draw_space(
            w,
            h,
            {
                f"{order}": variant_shape
                for order, (gift_idx, variant_shape) in enumerate(gift_place_order)
            },
        )
    else:
        print("NOT ALL GIFTS FIT!")
        draw_space(
            w,
            h,
            {
                f"{order}": variant_shape
                for order, (gift_idx, variant_shape) in enumerate(gift_place_order)
            },
        )

        print("DRAW SPACE:")
        draw_space(w, h, {"@": space_set})

        print()

    print()


print("END")
