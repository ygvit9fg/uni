# implement a password checker program that prompts the user to enter a password
# use conditional statemnts to checj if the passrod entered meets certain criteria
# provide feedback to the user , indicating whether their password meets the criteria or not



def checker(password):
    while True:
        has_uppercase = any(char.isupper() for char in password)
        has_lowercase = any(char.islower() for char in password)
        has_digit = any(char.isdigit() for char in password)
        has_min_length = len(password) >= 9

        if not has_min_length:
            password = input("your password`s length should be more than 8 chars: ")
        elif not has_uppercase:
            password = input("your password must provide at least 1 uppercase char: : ")
        elif not has_lowercase:
            password = input("your password must provide at least 1 lowercase char: : ")
        elif not has_digit:
            password = input("your password must provide at least 1 digit: ")
        else:
            return password


password = input("your password: ")
result = checker(password)

print(result)
