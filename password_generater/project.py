import random

# --- DATA SETS ---
# Manual lists of characters to use in the password
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]

symbols = [
    '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', 
    '.', '/', ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', 
    '_', '`', '{', '|', '}', '~'
]

# --- USER INPUT ---
# Get user requirements for the password length/composition
no_of_letters = int(input("How many letters you want in your password? "))
no_of_numbers = int(input("How many numbers you want in your password? "))
no_of_symbols = int(input("How many symbols you want in your password? "))

# --- CHARACTER SELECTION ---
password_list = []

# Select random symbols
for char in range(no_of_symbols):
    password_list.append(random.choice(symbols))

# Select random numbers
for char in range(no_of_numbers):
    password_list.append(random.choice(numbers))

# Select random letters
for char in range(no_of_letters):
    password_list.append(random.choice(letters))

# --- SHUFFLING & OUTPUT ---
# Shuffle the list to randomize the order of characters
random.shuffle(password_list)

# Build the final string from the shuffled list
password = ""
for char in password_list:
    password += char

print(f"Your generated password is: {password}")