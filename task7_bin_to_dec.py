# we need to write a func to convert a given binary string to its decimal equivalent and return it


def convert_dec(num):
    return bin(num)

def convert_bin(num2):
    return int(num2)



num = int(input("num in decimal: "))
num2 = int(input("number in binary: "),2)

result1 = convert_dec(num)
result2 = convert_bin(num2)
print(result1, result2)
