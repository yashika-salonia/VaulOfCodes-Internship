import random
import string

# Function to generate a secure random password
def generate_password(min_length, numbers=True, special_chars=True):
    letters=string.ascii_letters # a-zA-Z
    digits=string.digits # 0-9
    special=string.punctuation # special characters

    # Start with letters only
    characters=letters
    if numbers:
        characters += digits # Include digits if requested
    if special_chars:
        characters += special # Include special characters if requested


    pwd="" # Generated password
    meet_criteria=False # Flag to check if all required criteria are met
    has_number = False # Track if password contains a number
    has_special = False # Track if password contains a special character

    # Generate password until it meets the criteria or until it reaches the minimum length
    while not meet_criteria or len(pwd)<min_length:
        new_char=random.choice(characters) # Pick a random character
        pwd+=new_char

        # Check if the character is a digit or special character
        if new_char in digits:
            has_number=True
        elif new_char in special:
            has_special=True

        # Check if all selected options are fulfilled
        meet_criteria=True
        if numbers:
            meet_criteria=has_number
        if special_chars:
            meet_criteria=meet_criteria and has_special

    return pwd

# Get user input
min_length = int(input("Enter minimum password length: "))
has_number= input("Do u want to include numbers? (y/n): ").lower() == "y"
has_special = input("Do u want to include special characters? (y/n): ").lower() == "y"

# Generate and print the password
pwd=generate_password(min_length,has_number,has_special)
print(f"Generated password: {pwd}")