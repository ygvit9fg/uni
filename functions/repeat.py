from typing import List, Dict, Callabe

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


# ========= i want to repeat atm
balance: float = 0
def depost_func(num)-> int:
    global balance
    balance += num
    return balance

def balance_func() -> str | int:
    global balance
    return balance

def withdraw_func(num) -> int | str:
    global balance
    if balance >= num:
        balance -= num
        return balance
    else:
        return "your balance less than withdraw amount"

def atm(message: str) -> int | float | str:
    parts = List[str] = message.strip().split()
    if not parts:
        return "wrong command"
    op: str = parts[0].lower()

    operations: Dict[str, Callable[..., str]] = {
        "deposit": deposit_func,
        "withdraw": withdraw_func,
        "balance": balance_func
    }
    act = operations.get(op)
    if action is None:
        return "unknowm operation"
    if len(parts) < 2:
        return "not enough args"
    try:
        amount: float = float(parts[1])
    except ValueError:
        return "amount must be a num"

    return action(amount)



while True:
    user_inoput = input("your op and amount: ")
    if user_input.strip().lower() == "exit":
        break
    print(atm(user_input))


# i also want to repeat total_mass funcs:
gold: float = 19.32
silver: float = 10.49
topper: float = 8.96

def gold_func()
