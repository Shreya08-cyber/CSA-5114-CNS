import math

def encrypt(text, a, b):
    result = ""
    for char in text.upper():
        if char.isalpha():
            p = ord(char) - ord('A')    
            c = (a * p + b) % 26         
            result += chr(c + ord('A'))    
        else:
            result += char             
    return result

def decrypt(cipher, a, b):
    a_inv = pow(a, -1, 26)               
    result = ""
    for char in cipher.upper():
        if char.isalpha():
            c = ord(char) - ord('A')
            p = (a_inv * (c - b)) % 26  
            result += chr(p + ord('A'))
        else:
            result += char
    return result

text = input("Enter message: ")
a = int(input("Enter key a: "))
b = int(input("Enter key b: "))
if math.gcd(a, 26) != 1:
    print(f"Error: a = {a} is not allowed because gcd({a}, 26) != 1.")
else:
    encrypted = encrypt(text, a, b)
    decrypted = decrypt(encrypted, a, b)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
