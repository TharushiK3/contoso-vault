ALPHABET_SIZE = 26

def shift_char(message: str, key: int) -> str:
  shifted = ord(message) 
  if "A" <= message <= "Z":
       for i in range(key):
            if key > 0:
                shifted += 1
            else:
                shifted -= 1

            if shifted > ord("Z"): 
                shifted -= ALPHABET_SIZE # Subtracting to wrap around
            elif shifted < ord("A"): 
                shifted += ALPHABET_SIZE 

            return chr(shifted) 

       else:
           return message 



    # Encryption function
        
def encrypt(message: str, key: int) -> str:
    ciphertext: str = "" # Creating an empty string to store the ciphertext

    for letter in message: 
        ciphertext += shift_char(letter, key) # Calling the shift_char function 

    return ciphertext # Returning the final ciphertext string




   #decryption function
def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key) # Calling the encrypt function with a negative key value to shift each letter back to its original position and returning the final plaintext string


# Getting the user inputs
message: str = input("Message: ")
key: int = int(input("Key: "))

# Encrypting the message 
ciphertext = encrypt(message, key)
print("Ciphertext: ", ciphertext)

# Decrypting the ciphertext
plaintext = decrypt(ciphertext, key)    
print("Plaintext: ", plaintext)


# Assert 
assert message == plaintext, "The encryption-decryption loop doesn't close. " 

    