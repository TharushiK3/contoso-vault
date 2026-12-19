def count_letters(message: str) -> int:

    count: int = 0
    letter: str

    # Checking uppercase and lowercase letters
    for letter in message:

        if letter.isalpha():
            count += 1

    return count


# Getting the user input
message: str = input("Message: ")


# Counting the letters
total: int = count_letters(message)


# Displaying the number of letters
print("Letters:", total)