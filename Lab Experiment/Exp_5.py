# Affine Caesar Cipher

text = input("Enter the plaintext: ").upper()

a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))

# Check whether a and 26 are coprime
import math

if math.gcd(a, 26) != 1:
    print("Invalid value of a! Choose a coprime with 26.")
else:
    result = ""

    for ch in text:
        if ch.isalpha():
            p = ord(ch) - 65
            c = (a * p + b) % 26
            result += chr(c + 65)
        else:
            result += ch

    print("Encrypted Text:", result)
