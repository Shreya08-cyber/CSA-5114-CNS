keyword = "CIPHER"
alphabet = "abcdefghijklmnopqrstuvwxyz"
cipher_alpha = "".join(dict.fromkeys(keyword.lower() + alphabet))
table = str.maketrans(alphabet, cipher_alpha)

print("hello world".translate(table))
