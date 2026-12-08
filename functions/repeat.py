def calculator(op:str, num1:int, num2:int)->int:
    operation = {
        "divide": lambda num1, num2: num1 / num2,
        "multiply": lambda num1, num2: num1 * num2,
        "add": lambda num1 , num2: num1 + num2,
        "substract": lambda num1, num2: num1 - num2
    }

    act = operation.get(op)
    return act(num1, num2)


op = input("which operation will be: ")
num1 = float(input("1: "))
num2 = float(input("2: "))
print(calculator(op, num1, num2))
