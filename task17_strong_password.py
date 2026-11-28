# goal is to write a program that checks if a given password meets the following criteria
# the password must be longer than 12 chars
# the password must include at least one uppercase and lowercase chars
# the password must include at least one digit
# the password must include at leat one specual char like @ # $ % !
# if all criterias passed, func must return True

def strong_password(password):
    special_ch = "!@#$%^&*""()_+=-~?:;`"
    while True:
        has_uppercase = any(char.isupper() for char in password)
        has_lowercase = any(char.islower() for char in password)
        has_digit = any(char.isdigit() for char in password)
        has_min_length = len(password) > 12
        has_special = any(char in special_ch for char in password)
        if not has_min_length:
            password = input("your pswd must be longer than 12 chars: ")
        elif not has_special:
            password = input("must be at least one specific char in your pswd: ")
        elif not has_uppercase:
            password = input("must be at least one uppercase char here: ")
        elif not has_lowercase:
            password = input("must be at least one lowercase char here: ")
        elif not has_digit:
            password = input("must be at least one digit here: ")
        else:
            return True

password = input("your pswd: ")
result = strong_password(password)
print(result)
