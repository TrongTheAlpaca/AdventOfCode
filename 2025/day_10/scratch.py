# (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
#
#     0 1 2 3
#     3 5 4 7
#
# b5  1 1 0 0  x f (max 3)
# b4  1 0 1 0  x e (max 3)
# b3  0 0 1 1  x d (max 4)
# b2  0 0 1 0  x c (max 4)
# b1  0 1 0 1  x b (max 5)
# b0  0 0 0 1  x a (max 7)


def test(a, b, c, d, e, f):
    return (7 - a - b - d) + (4 - c - d - e) + (5 - b - f) + (3 - e - f)


def get_next(x):
    for a in range(x, -1, -1):
        for b in range(x - a, -1, -1):
            for c in range(x - b):
                for d in range(x - c):
                    for e in range(x - d):
                        for f in range(x - e):
                            for g in range(x - f):
                                for h in range(x - g):
                                    for i in range(x - h):
                                        for j in range(x - i):
                                            for k in range(x - j):
                                                for l in range(x - k):
                                                    yield (
                                                        a,
                                                        b,
                                                        c,
                                                        d,
                                                        e,
                                                        f,
                                                        g,
                                                        h,
                                                        i,
                                                        j,
                                                        k,
                                                        l,
                                                    )


for i in get_next(20):
    print(i)

# while True:
#     i += 1

#     for a in range(i):
#         for b in range(i - a):
#             for c in range(i - b):
#                 for d in range(i - c):
#                     for e in range(i - d):
#                         for f in range(i - e):
#                             if test(a, b, c, d, e, f) == 0:
#                                 print("HELLO!")
#                                 print(a, b, c, d, e, f)

#                                 exit()
