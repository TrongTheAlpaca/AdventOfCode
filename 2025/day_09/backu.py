# Keep your left hand on the wall
current_pos = INSIDE
while True:
    x, y = current_pos
    INNER_CIRCUMFERENCE.add((x, y))

    if DIRECTION == RIGHT:
        if (x, y - 1) not in CIRCUMFERENCE:
            current_pos = (x, y - 1)
            DIRECTION = UP
        elif (x + 1, y) not in CIRCUMFERENCE:
            current_pos = (x + 1, y)
            DIRECTION = RIGHT
        elif (x, y + 1) not in CIRCUMFERENCE:
            current_pos = (x, y + 1)
            DIRECTION = DOWN
        else:
            current_pos = (x - 1, y)
            DIRECTION = LEFT
    elif DIRECTION == UP:
        if (x - 1, y) not in CIRCUMFERENCE:
            current_pos = (x - 1, y)
            DIRECTION = LEFT
        elif (x, y - 1) not in CIRCUMFERENCE:
            current_pos = (x, y - 1)
            DIRECTION = UP
        elif (x + 1, y) not in CIRCUMFERENCE:
            current_pos = (x + 1, y)
            DIRECTION = RIGHT
        else:
            current_pos = (x, y + 1)
            DIRECTION = DOWN
    elif DIRECTION == LEFT:
        if (x, y + 1) not in CIRCUMFERENCE:
            current_pos = (x, y + 1)
            DIRECTION = DOWN
        elif (x - 1, y) not in CIRCUMFERENCE:
            current_pos = (x - 1, y)
            DIRECTION = LEFT
        elif (x, y - 1) not in CIRCUMFERENCE:
            current_pos = (x, y - 1)
            DIRECTION = UP
        else:
            current_pos = (x + 1, y)
            DIRECTION = RIGHT
    elif DIRECTION == DOWN:
        if (x + 1, y) not in CIRCUMFERENCE:
            current_pos = (x + 1, y)
            DIRECTION = RIGHT
        elif (x, y + 1) not in CIRCUMFERENCE:
            current_pos = (x, y + 1)
            DIRECTION = DOWN
        elif (x - 1, y) not in CIRCUMFERENCE:
            current_pos = (x - 1, y)
            DIRECTION = LEFT
        else:
            current_pos = (x, y - 1)
            DIRECTION = UP

    if current_pos == INSIDE:
        print("circled!")

        print(current_pos)
        string = ""
        for ym in range(y - 20, y + 20):
            row = ""
            for xm in range(x - 20, x + 20):
                if (xm, ym) == (x, y):
                    row += {LEFT: "<", RIGHT: ">", UP: "^", DOWN: "v"}[DIRECTION]
                elif (xm, ym) in CIRCUMFERENCE:
                    row += "#"
                elif (xm, ym) in INNER_CIRCUMFERENCE:
                    row += "x"
                else:
                    row += "."
            string += row + "\n"
        print(string)
        print()
        break
