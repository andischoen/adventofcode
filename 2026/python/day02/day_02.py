import os
from collections import Counter

def get_dist(path, waypoints):
    mapped = [waypoints[character] for character in path]

    curPos = 0
    dist = 0
    for p in mapped:
        if p == curPos:
            dist += 6
        else:
            dist += (p-curPos+6)%6
        curPos = p
    return dist


path = os.path.dirname(os.path.realpath(__file__))

f = open(path + "\\input.txt", "r")

path = f.read()

waypoints = dict[str, int]()
waypoints["r"] = 0
waypoints["o"] = 1
waypoints["y"] = 2
waypoints["g"] = 3
waypoints["b"] = 4
waypoints["v"] = 5

cnt = Counter(path)
sorted = "".join(["r" * cnt['r'],"v" * cnt['v'], "b" * cnt['b'],"g" * cnt['g'],"y" * cnt['y'],"o" * cnt['o']])
#print(sorted)

dist = get_dist(path, waypoints)

print(dist)

dist = get_dist(sorted, waypoints)
print(dist)