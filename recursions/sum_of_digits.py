# task is to create a recursive func to retirn the sum of all the digits in a given num
# for example: func(12345) output should be: 15
def sum_of_digits(num: int) -> int:
    if num == 0:
        return 0
    else:
        return (num%10) + sum_of_digits(num // 10)


print(sum_of_digits(12345))
