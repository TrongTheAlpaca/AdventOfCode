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


i = 6
while True:
    i += 1

    for a in range(i):
        for b in range(i - a):
            for c in range(i - b):
                for d in range(i - c):
                    for e in range(i - d):
                        for f in range(i - e):
                            print(a, b, c, d, e, f)
                            # if test(a, b, c, d, e, f) == 0:
                            #     print("HELLO!")
                            #     print(a, b, c, d, e, f)

                            # exit()


# (0,1,2,4,6,7,8,9)
# (0,1,2,3,5,8,9)
# (0,4,9) (0,2,5,6,9) (1,2,4,5,6,7,8,9) (6,7,8) (3,5,6,7,9) (2,5,6,7,9) (4,7) (1,4,7) (0,1,2,4,5,6,7,8) (4) (0,1,3,5,8,9) {68,67,74,42,163,102,98,105,76,93}
