import matplotlib.pyplot as plt

with open("input.txt", "r") as f:
    lines = [tuple(map(int, l.split(","))) for l in f.read().splitlines()]


# Your data: list of (x, y) coordinates
# points = [
#     (0, 0),
#     (10_000, 30_000),
#     (50_000, -20_000),
#     (100_000, 80_000),
# ]
points = lines
# points = [(1, 5), (4, 5), (4, 2), (1, 2)]

xs, ys = zip(*points)


fig, ax = plt.subplots()

# Draw dots
ax.scatter(xs, ys)

# Draw lines between them
ax.plot(xs, ys)

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_title("Points with lines")

# Keep aspect ratio square
ax.set_aspect("equal", adjustable="box")

for i_x, i_y in zip(xs, ys):
    plt.text(i_x, i_y, "({}, {})".format(i_x, i_y))

plt.show()
