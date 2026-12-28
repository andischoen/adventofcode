import os
import re
import itertools

path = os.path.dirname(os.path.realpath(__file__))

f = open(path + "/input05.txt", "r")

buttons = f.read().split(" ")

print(buttons)

display = "0"

# create combinations
# run through all combinations an execute operations
# store result in set
# sum all numbers in set

operandRegex = re.compile("[0-9]+")
substituteRegex = re.compile(r"\[([0-9]+)->([0-9]+)\]")

def backspace():
    global display
    if len(display) == 1:
        display = "0"
    else: 
        display = display[:len(display)-1]

def octal():
    global display
    display = oct(int(display))[2:]

def substitute(operation):
    global display
    match = substituteRegex.search(operation)
    display = display.replace(match[1],match[2])

def divide(operand):
    global display
    display = str(int(display)//operand)

def multiply(operand):
    global display
    display = str(int(display)*operand)

def append(operand):
    global display
    if display == "0":
        display = str(operand)
    else: 
        display += str(operand)

def getOperand(operation):
    match = operandRegex.search(operation)
    return int(match[0])


def operate(operation): 
    # next 2 lines for part 2
    global display
    tempDisplay = display
    #

    if "bksp" in operation:
        backspace()
    elif "oct" in operation:
        octal()
    elif "->" in operation:
        substitute(operation)
    elif "/" in operation:
        operand = getOperand(operation)
        divide(operand)
    elif "*" in operation:
        operand = getOperand(operation)
        multiply(operand)
    else:
        operand = getOperand(operation)
        append(operand)
    
    # next 2 lines for part 2   
    if len(display) > 4:
        display = tempDisplay
    # 

# tests
operate("[8]")
print("append 8 " + display)

operate("[8]")
print("append 8 " + display)

operate("[bksp]")
print("backspace " + display)

operate("[bksp]")
print("backspace " + display)

operate("[oct]")
print("octal " + display)

display = "8"
operate("[oct]")
print("octal " + display)

operate("[8]")
operate("[0->5]")
print("subs 0 with 5 (expected 158): " + display)

operate("[/2]")
print("divide by 2 (expected 79): " + display)

operate("[*2]")
print("multiply by 2 (expected 158): " + display)

numbers = set()
twoButtons = itertools.product(buttons, repeat=2)
threeButtons = itertools.product(buttons, repeat=3)

for b in buttons:
    display = "0"
    operate(b)
    numbers.add(display)

for twos in twoButtons:
    display = "0"
    for b in twos:
        operate(b)
    numbers.add(display)

for threes in threeButtons:
    display = "0"
    for b in threes:
        operate(b)
    numbers.add(display)

realNumbers = [int(x) for x in numbers]
print("result: " + str(sum(realNumbers)))

print("============ part 2 ================")
numbers = set("0")
newNumbers = set("0")
nextNumbers = set()
numbersAdded = True
# counter for checking with 3 button presses from part 1
# cnt = 3 
while numbersAdded:
    numbersAdded = False
    # cnt = cnt-1
    for n in newNumbers:
        for b in buttons:
            display = n
            operate(b)
            if display not in numbers:
                numbers.add(display)
                nextNumbers.add(display)
    if len(nextNumbers) > 0:
        numbersAdded = True
        newNumbers = set(nextNumbers)
        nextNumbers.clear()
    # if cnt == 0:
    #     numbersAdded = False

realNumbers = [int(x) for x in numbers]
print("result: " + str(sum(realNumbers)))