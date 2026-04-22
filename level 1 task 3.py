def is_valid_email(email):
    if "@" not in email or email.count("@")!=1:
        return False
    username,domain=email.split("@")
    if not username:
        return False
    if "." not in domain or domain.startswith(".")or domain.endswith("."):
        return False
    return True
email_input=input("enter an email address:")
if is_valid_email(email_input):
    print("valid email address.")
else:
    print("invalid email address.")