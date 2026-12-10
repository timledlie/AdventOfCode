with open("input.txt") as f:
    barcodes = [line.strip() for line in f.readlines()]

def is_sequence_possible(n, barcode):
    color_by_positionn = ['?'] * n
    for i in range(len(barcode)):
        color = barcode[i]
        j = i % n
        if color != '?':
            if color_by_positionn[j] == '?':
                color_by_positionn[j] = color
            elif color_by_positionn[j] != color:
                return False
    return True


total_instructions = 0
for barcode in barcodes:
    for n in range(1, len(barcode) + 1):
        if is_sequence_possible(n, barcode):
            break
    total_instructions += n

print(total_instructions)
