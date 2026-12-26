import os

path = os.path.dirname(os.path.realpath(__file__))

f = open(path + "/input04.txt", "r")

barcodes = f.readlines()
barcodes = [x.strip() for x in barcodes]

def getCandidateForEachNthLetter(barcode, n, i):
    for i in range(i-1, len(barcode), n):
        if barcode[i] != "?":
            return barcode[i]
    return "r"

def checkInstruction(barcode, instruction):
    repetions = -(len(barcode)//-len(instruction)) # ceil division
    fullInstr = instruction*repetions

    for i in range(len(barcode)):
        if barcode[i] != "?" and barcode[i] != fullInstr[i]:
            return False
    return True


def checkInstructionLength(barcode, i):
    instruction = ""
    for j in range(i,0,-1):
        instruction = getCandidateForEachNthLetter(barcode, i, j) + instruction

    return checkInstruction(barcode, instruction)

def getMinimalInstructionLength(barcode):
    for i in range(1,len(barcode)+1):
        if checkInstructionLength(barcode, i):
            return i
    return 0


total = 0
for barcode in barcodes:
    size = getMinimalInstructionLength(barcode)
    if(size == 0):
        print("bad barcode " + barcode)
    total += size

print("part 1: " + str(total))

part2Barcode = "".join(barcodes)
# print(part2Barcode)
total = getMinimalInstructionLength(part2Barcode)

print("part 2: " + str(total))