alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def vigenere(text, key, dec=False):
    key = key.upper()
    out, j = "", 0
    for c in text.upper():
        if c in alpha:
            shift = alpha.index(key[j % len(key)])
            if dec:
                shift = -shift
            out += alpha[(alpha.index(c) + shift) % 26]
            j += 1
        else:
            out += c
    return out

ct_vig = vigenere("ATTACK", "LEMON")
print(ct_vig, "->", vigenere(ct_vig, "LEMON", dec=True))
