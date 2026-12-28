def playfair(text, key, dec=False):
    grid = ""
    for c in (key + "ABCDEFGHIKLMNOPQRSTUVWXYZ").upper():
        if c.isalpha() and c != "J" and c not in grid:
            grid += c

    letters = [c.replace("J", "I") for c in text.upper() if c.isalpha()]
    if len(letters) % 2:
        letters.append("X")

    step = -1 if dec else 1
    out = ""
    for i in range(0, len(letters), 2):
        a, b = letters[i], letters[i + 1]
        r1, c1 = divmod(grid.index(a), 5)
        r2, c2 = divmod(grid.index(b), 5)
        if r1 == r2:
            out += grid[r1 * 5 + (c1 + step) % 5] + grid[r2 * 5 + (c2 + step) % 5]
        elif c1 == c2:
            out += grid[((r1 + step) % 5) * 5 + c1] + grid[((r2 + step) % 5) * 5 + c2]
        else:
            out += grid[r1 * 5 + c2] + grid[r2 * 5 + c1]
    return out

ct_pf = playfair("HIDE", "MONARCHY")
print(ct_pf, "->", playfair(ct_pf, "MONARCHY", dec=True))
