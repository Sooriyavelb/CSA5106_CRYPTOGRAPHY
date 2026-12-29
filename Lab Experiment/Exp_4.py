# Polyalphabetic Substitution Cipher

text = input("Enter the plaintext: ").upper()
key = input("Enter the key: ").upper()

result = ""
j = 0

for ch in text:
    if ch.isalpha():
        shift = ord(key[j % len(key)]) - 65

        encrypted = chr((ord(ch) - 65 + shift) % 26 + 65)

        result += encrypted
        j += 1
    else:
        result += ch

print("Encrypted Text:", result)
