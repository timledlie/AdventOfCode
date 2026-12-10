import itertools

with open("input.txt") as f:
    buttons = f.read().strip().split(' ')

possible_values = set()
for button_pushes in itertools.product(buttons, repeat=3):
    value = 0
    for button in button_pushes:
        if button == "[bksp]":
            value //= 10
        elif button == "[oct]":
            value = int(str(oct(value))[2:])
        elif button[2:4] == '->':
            old, new = button[1], button[4]
            value = int(str(value).replace(old, new))
        elif button[1] == '/':
            value //= int(button[2])
        elif button[1] == '*':
            value *= int(button[2])
        else:
            value = (value * 10) + int(button[1])
    possible_values.add(value)

print(sum(possible_values))
