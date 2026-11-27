# create a guessing game where the program randomly generates a number between 1 and 100
# prompt the use to guess the number
import random


def generate(num):
    gnum = random.randint(1,100)

    while num != gnum:
        if num > gnum:
            num =  int(input("too high, try again: "))
        elif num < gnum:
            num =  int(input("too low, try again: "))

    return gnum

num = int(input("try to guess int num: "))

result = generate(num)
print(result)
