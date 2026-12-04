with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

n_rows, n_cols = len(lines), len(lines[0])
total_squares = 0

for row in range(n_rows - 1):
    for col in range(n_cols - 1):
        if lines[row][col] == "#":
            for dim in range(1, min(n_cols - col, n_rows - row)):
                if all([
                    lines[row][col + dim] == "#",
                    lines[row + dim][col] == "#",
                    lines[row + dim][col + dim] == "#"
                ]):
                   total_squares += 1

print(total_squares)
