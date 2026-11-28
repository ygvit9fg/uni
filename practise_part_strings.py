# first func - goal is to take two paramters of the string type, whch are fractions with the same denominator, and returns
# a sum of expression of these frations and the resulting sum
def fractions(a: str, b: str) -> str:
    num1, den1 = map(int, a.split('/'))

    num2, den2 = map(int, b.split('/'))

    result_num = num1 + num2
    result_den = den1

    return f"{a} + {b} = {result_num}/{result_den}"

a = input("first number(through '/'): ")
b = input("second number(through '/'): ")
result1 = fractions(a, b)
print(result1)

# quick explanation - map is just a func that work like that: map(function, sequence) where "function" is what will be with the each element of the sequence
# and "sequence" is with what we are working. Here I got num1 as a numerator and den2 as a denominator. By description we know that denominators are always same
# so we just need to work with numerators, thats why I use map(func: (int) for all elements ,elements: input from a as a list because I also have .split() by the '/' sing ")

# task 2. quoter changer - qoal is to write a func that receives a string and replaces all " symbols with ' and vice versa

def quoter_changer(st):
    clean_str = ""
    for ch in st:
        if ch == '"':
            ch = "'"
        elif ch == "'":
            ch = '"'
        clean_str += ch
    return clean_str

st = input("message: ")
result2 = quoter_changer(st)
print(result2)


# task 3. finding the longest word - goal is to create a func that read word from input and analyze which one is longest and return it

def long_analyzer(st: list[str]) -> str:
    longest = ""
    for word in st:
        if len(word) > len(longest):
            longest = word
    return longest

st = input("your message: ").split()
result3 = long_analyzer(st)
print(result3)

# task 3 palindrome checker. the goal is to write a func that checks is input`s string is palindrome or not
# without any reverse functions

def is_palindrome(st: str) -> bool:
    clean_str = "".join(char.lower() for char in st if char.isalnum()) # here, clean str glue together each char from st (because of "".join()), but IF
                                                                        # char isalnum. isalnum() checks is char is digit OR word? if yes == pass

    left = 0
    right = len(st) - 1

    while left < right:

        if clean_str[left] != clean_str[right]:
            return False
        left += 1
        right -=1

    return True

st = input("message: ")
result4 = is_palindrome(st)
print(result4)

# task 5 - our goal is to write a func that accept symbols in input and we need to count each simple and provide it in ouput like:
# (how many symbols)(symbol by itself) (like for exampel inout is: aaabbddd ; output should be: 3a2b3d)

def string_compression(st):
    if not st:
        return ""

    count = 1
    current = st[0]
    clearone = []

    for ch in st[1:]:
        if ch == current:
            count +=1
        else:
            clearone.append(f"{count}{clearone}")
            count = 1
            current = ch
    clearone.append(f"{count}{clearone}")

    return "".join(clearone)

st = input("your input: ")
result5 = string_compression(st)
print(result5)
