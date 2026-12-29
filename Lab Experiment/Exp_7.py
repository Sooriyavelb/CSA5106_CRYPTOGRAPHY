# Simple Substitution Cipher Decryption

ciphertext = input("Enter the ciphertext: ")

# Substitution mapping
key = {
    '5': 'A',
    '3': 'G',
    '‡': 'O',
    '†': 'D',
    '0': 'L',
    ')': 'S',
    '6': 'I',
    '*': 'N',
    ';': 'T',
    '4': 'H',
    '8': 'E',
    '2': 'B',
    '.': 'R',
    '¶': 'V',
    ':': 'F',
    '(': 'M',
    '?': 'Y',
    '—': 'W',
    ']': 'P'
}

plaintext = ""

for ch in ciphertext:
    if ch in key:
        plaintext += key[ch]
    else:
        plaintext += ch

print("\nDecrypted Message:")
print(plaintext)
