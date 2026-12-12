def count_let(message: str) -> int:
    count: int = 0
    for letter in message:

        for letter in message:

            if "A" <= letter <= "Z" or "a" <= letter <= "z": # Checking uppercase and lowercase letters
                count += 1 
            elif "0" <= letter <= "9": 
                count += 1 

    return count 

# Getting the user input
message: str = input("Message: ")

# Counting the letters
total: int = count_let(message)

# Displaying the number of letters 
print("Number of letters: ", total)



       