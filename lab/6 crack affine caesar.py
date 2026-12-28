import math
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def mod_inverse(a, m=26):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None
def decrypt_affine(ciphertext, a, b):
    a_inv = mod_inverse(a, 26)
    if a_inv is None:
        return None
    result = []
    for ch in ciphertext.upper():
        if ch in ALPHABET:
            c = ALPHABET.index(ch)
            p = (a_inv * (c - b)) % 26
            result.append(ALPHABET[p])
        else:
            result.append(ch)
    return "".join(result)
def solve_from_frequency(c1_char, c2_char, sample_ciphertext):
    c1 = ALPHABET.index(c1_char.upper())
    c2 = ALPHABET.index(c2_char.upper())
    common_pairs = [("E", "T"), ("T", "E"), ("E", "A"), ("A", "E"), ("E", "O"), ("O", "E")]
    print(f"Testing ciphertext top letters: {c1_char} ({c1}), {c2_char} ({c2})\n")
    for p1_char, p2_char in common_pairs:
        p1 = ALPHABET.index(p1_char)
        p2 = ALPHABET.index(p2_char)
        dp = (p1 - p2) % 26
        dc = (c1 - c2) % 26
        inv_dp = mod_inverse(dp, 26)
        if inv_dp is None:
            continue
        a = (dc * inv_dp) % 26
        b = (c1 - a * p1) % 26
        if math.gcd(a, 26) == 1:
            preview = decrypt_affine(sample_ciphertext, a, b)
            print(f"Assume {p1_char}->{c1_char}, {p2_char}->{c2_char} => a={a}, b={b} | {preview}")

ciphertext = input("Enter ciphertext (or press Enter for demo): ").strip()
if not ciphertext:
    ciphertext = "BUUB" 

solve_from_frequency("B", "U", ciphertext)
