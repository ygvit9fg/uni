# goal is to write a func that delete everything in parentheses and the parantheses themselves and return the cleaned text


def shortener(st):
    clean = ""
    depth = 0
    for char in st:
        if char == "(":
            depth += 1
        if char == ")":
            depth -= 1
        if depth == 0 and char != ")" and char !=  "(":
            clean += char
    return clean

st = input("your message: ")
result = shortener(st)
print(result)
