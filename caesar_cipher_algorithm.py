# Caesar Cipher Encryption and Decryption
# Language: Python
# Key Feature: User can input message and shift value
def caesar_encrypt(text, shift):
    """Encrypts the text using Caesar Cipher."""
    result = ""
    for char in text:
        if char.isalpha():  # Only shift letters
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char  # Keep spaces/punctuation as is
    return result


def caesar_decrypt(text, shift):
    """Decrypts the text using Caesar Cipher."""
    return caesar_encrypt(text, -shift)


# ---- Main Program ----
if __name__ == "__main__":
    # Taking user input
    message = input("Enter your message: ")
    shift = int(input("Enter shift value (e.g., 3): "))

    # Encryption
    encrypted = caesar_encrypt(message, shift)
    print("\nEncrypted:", encrypted)

    # Decryption
    decrypted = caesar_decrypt(encrypted, shift)
    print("Decrypted:", decrypted)
