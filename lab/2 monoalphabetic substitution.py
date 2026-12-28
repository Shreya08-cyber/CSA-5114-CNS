alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
key = "QWERTYUIOPASDFGHJKLZXCVBNM"
msg = "ATTACK"

enc = "".join(key[alpha.index(c)] if c in alpha else c for c in msg)
dec = "".join(alpha[key.index(c)] if c in key else c for c in enc)
print(enc, dec)
