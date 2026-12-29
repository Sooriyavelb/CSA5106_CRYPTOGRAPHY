# Monoalphabetic Substitution Cipher

import string

plain = string.ascii_uppercase
cipher = "QWERTYUIOPASDFGHJKLZXCVBNM"

text = input("Enter the plaintext: ").upper()

encrypted = ""

for ch in text:
    if ch in plain:
        encrypted += cipher[plain.index(ch)]
    else:
        encrypted += ch

print("Encrypted text:", encrypted)
