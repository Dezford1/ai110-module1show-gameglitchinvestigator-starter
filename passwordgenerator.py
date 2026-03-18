import random
letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
           'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
           'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
           'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
digits = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+']

print("Welcome to the password generator")
user_letters = int(input("How many latters would u like: "))
user_digits = int(input("How many numbers u want: "))
user_symbols = int(input("How many symbols: "))

password = []
for i in range(1, user_letters+1):
    password.append(random.choice(letters))
    

for i in range(1, user_digits+1):
    password.append(random.choice(digits))

for i in range(1, user_symbols+1):
    password.append(random.choice(symbols))

print(password)
random.shuffle(password)
print(password)

passworddd=""
for char in password:
    passworddd += char

print(passworddd)