
def encrypt(message, shift):
    result = ""

    for ch in message:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')

            new_char = chr((ord(ch) - base + shift) % 26 + base)
            result += new_char
        else:
            result += ch

    return result


def decrypt(message, shift):
    return encrypt(message, -shift)


print("1. Encrypt")
print("2. Decrypt")

choice = int(input("Enter choice: "))

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

if choice == 1:
    print("Encrypted:", encrypt(message, shift))

elif choice == 2:
    print("Decrypted:", decrypt(message, shift))

else:
    print("Invalid choice")
