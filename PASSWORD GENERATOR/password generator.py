import random
import string

print("===== Strong Password Generator =====")

# Ask for password length
while True:
    try:
        length = int(input("Enter password length (min 4): "))
        if length >= 4:
            break
        else:
            print("Length must be at least 4!")
    except:
        print("Please enter a valid number.")

# Ask for character types
characters = ""

lower = input("Include lowercase letters? (y/n): ").lower()
if lower == "y":
    characters += string.ascii_lowercase

upper = input("Include uppercase letters? (y/n): ").lower()
if upper == "y":
    characters += string.ascii_uppercase

digits = input("Include digits? (y/n): ").lower()
if digits == "y":
    characters += string.digits

symbols = input("Include symbols? (y/n): ").lower()
if symbols == "y":
    characters += string.punctuation

# If user selects nothing
if characters == "":
    print("No character type selected! Using all character types by default.")
    characters = string.ascii_letters + string.digits + string.punctuation

# Generate password
password = "".join(random.choice(characters) for _ in range(length))

print("\nYour strong password:")
print(password)

# Save to file
save = input("\nSave this password to passwords.txt? (y/n): ").lower()
if save == "y":
    with open("passwords.txt", "a") as f:
        f.write(password + "\n")
    print("Password saved successfully!")
else:
    print("Password not saved.")

print("\nThank you for using Password Generator!")
