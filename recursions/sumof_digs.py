# task is to use recursion to write a func that calculates the sum of the digits of a natural num, like 87 == 8 + 7 = 15
def sumof(num: int) -> float:
    if num <= 10:
        return num
    if num > 10:
        lst = num % 10
        rmn = num // 10
        return lst + sumof(rmn)

num_str = input("your num: ")
num = int(num_str)
print(sumof(num))
