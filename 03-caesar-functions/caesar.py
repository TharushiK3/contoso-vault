ALPHABET_SIZE: int = 26


def shift_char(character: str, key: int) -> str:

    if not character.isalpha(): # checking whether the character is a letter
        return character

    base: int

    if character.isupper(): # Checking whether the character is uppercase
        base = ord('A')
    else:
        base = ord('a')

    position: int = ord(character) - base # finding the position of the character in the alphabet (0-25)
    shifted_position: int = (position + key) % ALPHABET_SIZE # shifting the position by the key and wrapping around 

    shifted_character: str = chr(shifted_position + base) # converting the shifted position back to a character
    return shifted_character


def encrypt(message: str, key: int) -> str:

    ciphertext: str = ""
    letter: str

    for letter in message:
        ciphertext += shift_char(letter, key)

    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:

    return encrypt(ciphertext, -key)

if __name__ == "__main__": # main guard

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





