#!/bin/python3

words = []
file = open("resources/words")
for i in file:
    words.append(i[:-1])
file.close()

from random import randint

word = list(words[randint(0, len(words) - 1)].upper())
Nword = []
for i in range(len(word)):
    Nword.append("_")

viseln = []
viseln.append("    \n    \n    \n8   \n")
viseln.append("    \n   |\n   |\n8  |\n")
viseln.append(" ___\n   |\n   |\n8  |\n")
viseln.append(" ___\n | |\n   |\n8  |\n")
viseln.append(" ___\n | |\n o |\n8  |\n")
viseln.append(" ___\n | |\n o |\n8T |\n")
viseln.append(" ___\n | |\n 8 |\n T |\n")
viseln.append(" ___\n | |\n 8 |\n   |\n")
viselncnt = 0


def game_print():
    print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
    print(viseln[viselncnt])
    print()
    t = ""
    for i in Nword:
        t += i
    print(t)


def game_update(inp):
    inp = inp.upper()
    global viselncnt
    if len(inp) != 1 or inp == "*":
        return
    if inp not in word:
        viselncnt += 1
        return
    while inp in word:
        i = word.index(inp)
        Nword[i] = word[i]
        word[i] = "*"


running = 1
game_print()
while running:
    inp = input()
    game_update(inp)
    game_print()
    if viselncnt == 7:
        running = 0
        t = ""
        for i in range(len(word)):
            if word[i] == "*":
                t += Nword[i]
            else:
                t += word[i]
        print("\nCongrat.\nu die\nword was be:", t)
    if word.count("*") == len(word):
        running = 0
        print("Congrat!!!\nU WIN")
