import time

# Target password we want to find
correct_password = "monkey123"

# Open and read the password list
with open("passwords.txt", "r") as file:
    passwords = [line.strip() for line in file]

# Try each password in the list
for password in passwords:
    print(f"Trying password: {password}")
    time.sleep(0.5)  # Wait for half a second between attempts
    if password == correct_password:
        print(f"Password found: {password}")
        break
else:
    print("Password not found in dictionary.")
