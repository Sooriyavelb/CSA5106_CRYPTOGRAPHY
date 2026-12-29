# Monoalphabetic Cipher Using Keyword

import string

plain = string.ascii_uppercase
key = "CIPHER"

# Generate cipher alphabet
cipher = ""

for ch in key + plain:
    if ch not in cipher:
        cipher += ch

print("Plain Alphabet :", plain)
print("Cipher Alphabet:", cipher)

text = input("\nEnter the plaintext: ").upper()

encrypted = ""

for ch in text:
    if ch in plain:
        encrypted += cipher[plain.index(ch)]
    else:
        encrypted += ch

print("Encrypted Text:", encrypted)
