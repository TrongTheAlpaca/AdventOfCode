import sympy as sp
import numpy as np

# a, b, c, d = sp.symbols("a b c d")

# equations = [
#     a + b + c - 10,
#     a + c + d - 11,
#     a + c + d - 11,
#     a + b - 5,
#     a + b + c - 10,
#     c - 5,
# ]

# solution = sp.solve(equations, [a, b, c, d], dict=True)
# print(solution)

# 5
A = np.array(
    [
        [1, 1, 1, 0],
        [1, 0, 1, 1],
        [1, 0, 1, 1],
        [1, 1, 0, 0],
        [1, 1, 1, 0],
        [0, 0, 1, 0],
    ]
)

b = np.array([10, 11, 11, 5, 10, 5])

sol = np.linalg.lstsq(A, b)[0].round()

print(sol)

exit()
# fmt: off
# [.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}

def f(a, b, c, d):
    return all([
        (a + b + c + 0) == 10,
        (a + 0 + c + d) == 11,
        (a + 0 + c + d) == 11,
        (a + b + 0 + 0) ==  5,
        (a + b + c + 0) == 10,
        (0 + 0 + c + 0) ==  5,
    ])
# fmt: on

m = 10
is_unsolved = True
while is_unsolved:
    for i in range(m + 1):
        for j in range(m + 1 - i):
            for k in range(m + 1 - i - j):
                a = m - i - j - k
                b = m - a - i - j
                c = m - a - b - i
                d = m - a - b - c
                print(a, b, c, d)
                if f(a, b, c, d):
                    print(f"SOLVED: (n_press={sum([a, b, c, d])})", a, b, c, d)
                    is_unsolved = False

    m += 1
