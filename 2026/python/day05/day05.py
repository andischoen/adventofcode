import os
import re

path = os.path.dirname(os.path.realpath(__file__))

f = open(path + "/input-example.txt", "r")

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