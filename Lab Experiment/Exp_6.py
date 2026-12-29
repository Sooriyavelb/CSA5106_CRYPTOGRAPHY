# Breaking Affine Cipher

import math

cipher = input("Enter the ciphertext: ").upper()

a = 3
b = 15

# Find modular inverse of a
for i in range(26):
    if (a * i) % 26 == 1:
        inverse = i
        break

plain = ""

for ch in cipher:
    if ch.isalpha():
        c = ord(ch) - 65

        p = (inverse * (c - b)) % 26

        plain += chr(p + 65)
    else:
        plain += ch

print("Key a:", a)
print("Key b:", b)
print("Decrypted Text:", plain)
