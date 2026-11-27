#we need to write a func that takes an integer, extrracts its rightmost digit,
#converts that digits to its binary representation, and return the bin string

def rightmost(num):
    while(num // 10 != 0):
        num = num%10

    return bin(num)

num = int(input("your num in int: "))

result = rightmost(num)
print(result[2:])
