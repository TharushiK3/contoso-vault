ALPHABET_SIZE: int = 26


def shift_char(character: str, key: int) -> str:

    if not character.isalpha():
        return character

    base: int

    if character.isupper():
        base = ord('A')
    else:
        base = ord('a')

    position: int = ord(character) - base
    shifted_position: int = (position + key) % ALPHABET_SIZE

    shifted_character: str = chr(shifted_position + base)
    return shifted_character


def encrypt(message: str, key: int) -> str:

    ciphertext: str = ""
    letter: str

    for letter in message:
        ciphertext += shift_char(letter, key)

    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:

    return encrypt(ciphertext, -key)


# Getting the user inputs
message: str = input("Message: ")
key: int = int(input("Key: "))


# Encrypting the message
ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)


# Decrypting the ciphertext
plaintext: str = decrypt(ciphertext, key)
print("Plaintext:", plaintext)


# Assert
assert message == plaintext, "The encryption-decryption loop doesn't close."





