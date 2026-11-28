# goal is to write function that delete "@" signs in the iput str

def deleted(str):
    clean_str = ""
    for ch in str:
        if ch == "@":
            pass
        else:
            clean_str += ch
    return clean_str

str = input("your message: ")
result = deleted(str)
print(result)

# I got it wrong, we need to write a func that read sing "@" as a backspace

def cleaned(a):
    final_str = ""
    for ch in a:
        if ch == "@":
            if final_str:
                final_str = final_str[:-1]
            else:
                continue
        else:
            final_str += ch
    return final_str

a = input("type your message: ")
result2 = cleaned(a)
print(result2)
