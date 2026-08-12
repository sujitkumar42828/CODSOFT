import random
import string

print("=== MY PASSWORD GENERATOR ===")
length = int(input("Enter password length: "))
print("1. Simple Password")
print("2. Strong Password")
choice = int(input("Enter your choice: "))

if choice == 1:
    characters = string.ascii_letters
elif choice == 2:
    characters = string.ascii_letters + string.digits + string.punctuation
else:
    print("Invalid choice")
    exit()

password = ""

for i in range(length):
    password += random.choice(characters)
print("Your Generated Password:", password)
