def caesar_shifts(text: str) -> dict[int, str]:
    results = {}
    for k in range(1, 26):
        shifted = []
        for ch in text:
            if "A" <= ch <= "Z":
                base = ord("A")
                shifted.append(chr((ord(ch) - base + k) % 26 + base))
            elif "a" <= ch <= "z":
                base = ord("a")
                shifted.append(chr((ord(ch) - base + k) % 26 + base))
            else:
                shifted.append(ch)
        results[k] = "".join(shifted)
    return results
message = "HELLO, WORLD!"
for k, cipher in caesar_shifts(message).items():
    print(f"k={k:2d}: {cipher}")
