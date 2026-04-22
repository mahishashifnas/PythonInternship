def check_password(password):
    has_upper = False
    has_lower = False 
    has_digit = False
    has_special = False
    if len(password)< 8:
        print("password is too short.It should be at least 8 characters.")
        return
    for char in password:
        if char.isupper():
            has_upper=True
        elif char.islower():
            has_lower=True
        elif char.isdigit():
            has_digit=True
        elif not char.isalnum():
            has_special=True
    if has_upper and has_lower and has_digit and has_special:
        print("strong password!")
    else:
        print("weak password.Make sure it has:")
        if not has_upper:
            print("- An uppercase letter")
        if not has_lower:
            print("-An lowercase letter")
        if not has_digit:
            print("-A number")
        if not has_special:
            print("-A special character")
user_password=input("enter your password:")
check_password(user_password)