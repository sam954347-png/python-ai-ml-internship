
password = input("Enter your password: ")

has_digit = False
has_upper = False
has_special = False

for ch in password:
    if ch.isdigit():
        has_digit = True
    elif ch.isupper():
        has_upper = True
    elif not ch.isalnum():
        has_special = True

if len(password) >= 8 and has_digit and has_upper and has_special:
    print("Strong Password")
else:
    print("Weak Password")

    if len(password) < 8:
        print("Password must contain at least 8 characters")
    if not has_digit:
        print("Add at least one digit")
    if not has_upper:
        print("Add at least one uppercase letter")
    if not has_special:
        print("Add at least one special character")
