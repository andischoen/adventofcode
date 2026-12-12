import os

path = os.path.dirname(os.path.realpath(__file__))

f = open(path + "\\input.txt", "r")

forrest = f.readlines()
forrest = [x.strip() for x in forrest]

def isSquare(x, y, side):
    sidex,sidey = side
    if x+sidex >= len(forrest[y]) or y+sidey+sidex >= len(forrest):
        return False
    if x-sidey < 0:
        return False

    topRight = forrest[y+sidey][x+sidex]
    bottomRight = forrest[y+sidey+sidex][x+sidex-sidey]
    bottomLeft = forrest[y+sidex][x-sidey]
    if topRight == "#" and bottomRight == "#" and bottomLeft == "#":
        return True
    else:
        return False

def getSquares(x, y):
    cnt = 0
    side = 0
    for x1 in range(x+1, len(forrest[x])):
        side += 1
        if forrest[y][x1] == "#":
            if isSquare(x, y, (side,0)): cnt += 1
    return cnt

def getSquares2(x, y):
    cnt = 0
    for x1 in range(x+1, len(forrest[x])):
        for y1 in range(y, len(forrest)):
            if forrest[y1][x1] == "#":
                sidex = x1 - x
                sidey = y1 - y
                if isSquare(x, y, (sidex,sidey)): cnt += 1
    return cnt



cnt  = 0
for y in range(len(forrest)-1):
    for x in range(len(forrest[y])-1):
        if forrest[y][x] == "#":
            cnt += getSquares(x, y)


print("day03-1: " + str(cnt))

cnt  = 0
for y in range(len(forrest)-1):
    for x in range(len(forrest[y])-1):
        if forrest[y][x] == "#":
            cnt += getSquares2(x, y)

print("day03-2: " + str(cnt))
        