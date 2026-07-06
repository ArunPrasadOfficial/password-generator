# ========Password Generator=========
import random
import string
print("===== PASSWORD GENERATOR =====")
l = int(input("Enter password length: "))
characters = string.ascii_letters + string.digits + string.punctuation
password = ""
for i in range(l):
    password += random.choice(characters)
print("Generated Password:", password)