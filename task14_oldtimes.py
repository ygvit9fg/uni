# our task is to build a func that writes nmessafes with alternating upper and lower case letters. with any string
#  spaces and punctuation marks shouldnt disrupt the alternating case of char

def alternating(a):
    result =""
    next_uppercase = False # here next_uppercase = False, it means that uppercase = false, lowercase = true:
    for ch in a:
        if ch.isalpha():
            if next_uppercase:
                result += ch.upper()
            else:
                result += ch.lower()

            next_uppercase = not next_uppercase
        else:
            result += ch
    return result
a = input("your message: ")
final = alternating(a)
print(final)
