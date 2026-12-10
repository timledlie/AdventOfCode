with open("input.txt") as f:
    buttons = f.read().strip().split(' ')

def four_digit_cap(v1, v2):
    if v2 > 9999:
        return v1
    return v2

all_values, new_values = {0}, {0}
while True:
    values_next = set()
    for v1 in new_values:
        for button in buttons:
            if button == "[bksp]":
                v2 = v1 // 10
            elif button == "[oct]":
                v2 = four_digit_cap(v1, int(str(oct(v1))[2:]))
            elif button[2:4] == '->':
                old, new = button[1], button[4]
                v2 = int(str(v1).replace(old, new))
            elif button[1] == '/':
                v2 = v1 // int(button[2])
            elif button[1] == '*':
                v2 = four_digit_cap(v1, v1 * int(button[2]))
            else:
                v2 = four_digit_cap(v1, (v1 * 10) + int(button[1]))
            values_next.add(v2)
    new_values = values_next - all_values
    if not new_values:
        break
    values_next = new_values
    all_values |= new_values

print(sum(all_values))
