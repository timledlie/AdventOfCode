with open("input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

n_rows, n_cols = len(lines), len(lines[0])
total_squares = 0

for r0 in range(n_rows - 1):
    for c0 in range(n_cols - 1):
        if lines[r0][c0] == "#":
            for delta_col in range(1, min(n_cols - c0, n_rows - r0)):
                for delta_row in range(0, n_rows - r0):
                    r1 = r0 + delta_row
                    c1 = c0 + delta_col
                    r2 = r1 + delta_col
                    c2 = c1 - delta_row
                    r3 = r2 - delta_row
                    c3 = c2 - delta_col
                    if all([
                        0 <= r1 < n_rows,
                        0 <= r2 < n_rows,
                        0 <= r3 < n_rows,
                        0 <= c1 < n_cols,
                        0 <= c2 < n_cols,
                        0 <= c3 < n_cols
                    ]) and all([
                        lines[r1][c1] == "#",
                        lines[r2][c2] == "#",
                        lines[r3][c3] == "#",
                    ]):
                        total_squares += 1

print(total_squares)
