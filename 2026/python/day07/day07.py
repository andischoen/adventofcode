import os,re

path = os.path.dirname(os.path.realpath(__file__))

f = open(path + "/input07.txt", "r")

rawInstructions = f.read().splitlines()

exactRegex = re.compile(r"([A-Z]+) is at ([0-9]+),([0-9]+)")
betweenRegex = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")
fromRegex = re.compile(r"([A-Z]+) is ([\+\-][0-9]+),([\+\-][0-9]+) from ([A-Z]+)")

locations = dict()
fromInstr = dict()
betweenInstr = dict()


for ins in rawInstructions:
    m = exactRegex.match(ins)
    if m != None:
        locations[m[1]] = (int(m[2]), int(m[3]))
    else:
        m = betweenRegex.match(ins)
        if m != None:
            betweenInstr[m[1]] = (m[2], m[3])
        else:
            m = fromRegex.match(ins)
            fromInstr[m[1]] = ((int(m[2]),int(m[3])),m[4])


print(locations)
print(betweenInstr)
print(fromInstr)

def resolve(position, locations, betweenInstr, fromInstr):
    if position in locations:
        return locations[position]
    else:
        if position in betweenInstr:
            instr = betweenInstr[position]
            a = instr[0]
            b = instr[1]
            posA = resolve(a, locations, betweenInstr, fromInstr)
            posB = resolve(b, locations, betweenInstr, fromInstr)
            x = abs(posA[0]+posB[0])//2
            y = abs(posA[1]+posB[1])//2
            locations[position] = (x,y)
            return (x,y)
        else:
            instr = fromInstr[position]
            (dX, dY) = instr[0]
            a = instr[1]
            posA = resolve(a, locations, betweenInstr, fromInstr)
            x = posA[0] + dX
            y = posA[1] + dY
            locations[position] = (x,y)
            return (x,y)

    
pos = resolve("SHOVEL", locations, betweenInstr, fromInstr)

print(pos)

