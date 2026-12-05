# task is to create , as I undestood just a calculator that do things correspond to the inout letters, like if I have divide - it will divie nums

def calculator(op: str, num1: int, num2:int)->int:
    function = { # literally the same atsk as a task from previous calc that reacted on symbols, but here just words instead of * / + -
        "divide": lambda num1, num2: num1 / num2, # so I initialize some functions through lambda for each word and collect it in dict
        "substract": lambda num1, num2: num1-num2, # so here word of the action is the key, and value is just a lambda with function equivalent to that key
        "add": lambda num1, num2: num1 + num2, # then, I took key that matchs with the input word and refer it to the act variable
        "multiply": lambda num1,num2: num1 * num2
    }
    act = function.get(op) # now, act = lambda. for example if input is add, "act" will provide lambda num1, num2: num1 + num2 , thats it
    return act(num1, num2)

op = input("operation will be: ")
num1 = float(input("first num: "))
num2 = float(input("second num: "))

print(calculator(op, num1, num2))
