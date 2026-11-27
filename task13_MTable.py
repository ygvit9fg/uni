# goal is to create a program that generates a multiplication table for a given number
# prompt the ise to enter a number
# use nested loops to generate a multiplication table up to 10 for the number entered

def table(num):
    while True:
        if num > 10:
            num = int(input("maximum value is 10, try again: "))
        else:
            break

    for i in range(1, num+1):
        for j in range(1, num+1):
            print(f"{i} x {j} = {i * j}")


num = int(input("for which number you want your table: "))
result = table(num)

print(result)
