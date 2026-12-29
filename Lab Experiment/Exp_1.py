# Caesar Cipher Encryption

text = input("Enter the message: ")
k = int(input("Enter the key (1-25): "))

if k < 1 or k > 25:
    print("Invalid key! Enter a value between 1 and 25.")
else:
    result = ""

    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + k) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + k) % 26 + 97)
        else:
            result += char

    print("Encrypted message:", result)
