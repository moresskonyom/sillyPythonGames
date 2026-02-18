#!/bin/python3

from ast import Global
import random

random.seed()
gamemap = []
gm_rows = 25
gm_cols = 30
player_pos = [0, 0]
running = 1
score = [0]


def gamemap_clear():
    gamemap = []


def gamemap_print():
    print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
    print("SCORE:", score[0])
    for i in range(gm_rows):
        t = ""
        for j in range(gm_cols):
            if [i, j] == player_pos:
                t += "@"
            elif len(gamemap[i][j]) == 0:
                t += "."
            else:
                t += gamemap[i][j][0]
        print(t)


def gamemap_init(cols, rows, tres, traps):
    for i in range(cols):
        gamemap.append([])
        for j in range(rows):
            gamemap[i].append([])
    tre_poses = []
    tra_poses = []
    while tres:
        tpos = [
            (random.randint(0, gm_rows - 1)),
            (random.randint(0, gm_cols - 1)),
        ]
        if not tpos in tre_poses and tpos != player_pos:
            tre_poses.append(tpos)
            tres -= 1
    while traps:
        tpos = [
            (random.randint(0, gm_rows - 1)),
            (random.randint(0, gm_cols - 1)),
        ]
        if (
            not tpos in tre_poses
            and not tpos in tra_poses
            and tpos != player_pos
        ):
            tra_poses.append(tpos)
            traps -= 1
    for i in tre_poses:
        gamemap[i[0]][i[1]].append("X")
    for i in tra_poses:
        gamemap[i[0]][i[1]].append("#")


def game_update(inp):
    if inp == "w":
        if player_pos[0] == 0:
            return 1
        else:
            player_pos[0] -= 1
    elif inp == "a":
        if player_pos[1] == 0:
            return 1
        else:
            player_pos[1] -= 1
    elif inp == "s":
        if player_pos[0] == gm_rows - 1:
            return 1
        else:
            player_pos[0] += 1
    elif inp == "d":
        if player_pos[1] == gm_cols - 1:
            return 1
        else:
            player_pos[1] += 1
    if len(gamemap[player_pos[0]][player_pos[1]]) > 0:
        t = gamemap[player_pos[0]][player_pos[1]][0]
        if t == "X":
            gamemap[player_pos[0]][player_pos[1]].pop()
            score[0] += 500
        if t == "#":
            gamemap[player_pos[0]][player_pos[1]].pop()
            score[0] -= 1000


gamemap_init(gm_rows, gm_cols, 5, 100)
inp = ""
while inp != "q":
    gamemap_print()
    inp = input()
    game_update(inp)
