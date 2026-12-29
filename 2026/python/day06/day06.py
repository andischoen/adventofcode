import os

path = os.path.dirname(os.path.realpath(__file__))

f = open(path + "/input.txt", "r")

lines = f.read().splitlines()

connections = dict()

for l in lines: 
    parts = l.split("-")
    id = parts[0]
    connectedIds = parts[1].split(",")
    connections.setdefault(id, set())
    connections[id].update(connectedIds)
    for c in connectedIds:
        connections.setdefault(c, set())
        connections[c].add(id)

#print(connections)

corners = list(filter(lambda c: len(connections[c]) == 2, connections))

#print(corners)

start = corners[0]
square = [[start]]
sides = list(connections[start])
nxt = sides[0]
alreadyPlaced = set()
alreadyPlaced.add(start)

# right
while len(connections[nxt]) > 2: #7 5
    square[0].append(nxt)
    alreadyPlaced.add(nxt)
    last = start
    start = nxt
    nxt = next(x for x in connections[start] if (len(connections[x]) < 4 and x != last))
square[0].append(nxt)
alreadyPlaced.add(nxt)

# down
start = corners[0]
nxt = sides[1]
sidelength= len(square[0])
while len(connections[nxt]) > 2:
    square.append([nxt]*(sidelength))
    alreadyPlaced.add(nxt)
    last = start
    start = nxt
    nxt = next(x for x in connections[start] if (len(connections[x]) < 4  and x != last))
square.append([nxt]*sidelength)
alreadyPlaced.add(nxt)

for i in range(1, sidelength):
    for j in range(1, sidelength):
        above = square[i-1][j]
        left = square[i][j-1]
        candidates = list(connections[above].intersection(connections[left]))
        nxt = next(x for x in candidates if x not in alreadyPlaced)
        alreadyPlaced.add(nxt)
        square[i][j] = nxt


for l in square:
    print(l)

print("middle node id: " + square[(sidelength//2)][(sidelength//2)])