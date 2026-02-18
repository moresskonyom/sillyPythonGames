#!/bin/python3

Xfield = []
Ofield = []

field_size = [20, 20]


def print_field():
    t = " "
    for i in range(field_size[0]):
        t += str(i % 10)
    print(t)
    for i in range(field_size[0]):
        t = str(i % 10)
        for j in range(field_size[1]):
            lt = [j, i]
            if lt in Xfield:
                t += "X"
            elif lt in Ofield:
                t += "O"
            else:
                t += "."
        print(t)


def tuple_gen(fi, x, y):
    lt = []
    for i in range(x - 1, x + 2):
        for j in range(y - 1, y + 2):
            t = [i, j]
            if t in fi:
                lt.append(t)
    return lt


def mask_check(fi, x, y):
    if [x - 1, y] in fi and [x + 1, y] in fi:
        return 1
    elif [x - 1, y - 1] in fi and [x + 1, y + 1] in fi:
        return 1
    elif [x, y - 1] in fi and [x, y + 1] in fi:
        return 1
    elif [x - 1, y + 1] in fi and [x + 1, y - 1] in fi:
        return 1
    else:
        return 0


running = 1
hod = 0
t = 0
while running:
    print_field()
    if hod & 1:
        t = input("Hod nuley: ")
    else:
        t = input("Hod Xsov: ")
    if t == "q":
        running = 0
        break
    if hod & 1:
        xy = t.split(" ")
        try:
            xy = [int(xy[0]), int(xy[1])]
        except ValueError:
            continue
        if len(xy) == 2:
            if xy in Xfield or xy in Ofield:
                continue
            Ofield.append(xy)
            tests = tuple_gen(Ofield, xy[0], xy[1])
            for i in tests:
                if mask_check(Ofield, i[0], i[1]):
                    print_field()
                    print("Nulls are win!!!!!\nCongrat!!!!!")
                    running = 0
                    break
    else:
        xy = t.split(" ")
        try:
            xy = [int(xy[0]), int(xy[1])]
        except ValueError:
            continue
        if len(xy) == 2:
            if xy in Ofield or xy in Xfield:
                continue
            Xfield.append(xy)
            tests = tuple_gen(Xfield, xy[0], xy[1])
            for i in tests:
                if mask_check(Xfield, i[0], i[1]):
                    print_field()
                    print("Xses are win!!!!!\nCongrat!!!!!")
                    running = 0
                    break
    hod ^= 1
