import os

path = os.path.dirname(os.path.realpath(__file__))

f = open(path + "/input-example.txt", "r")

buttons = f.read().split(" ")

print(buttons)