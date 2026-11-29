def validate_username():
    username = input("Enter username: ")

    if username.strip() == "":
        print("Invalid Username: Username cannot contain only spaces")

    elif len(username) < 5:
        print("Invalid Username: Username must contain at least 5 characters")

    elif username.lower() == "admin":
        print("Invalid Username: Admin is not allowed")

    else:
        print("Valid Username")


validate_username()