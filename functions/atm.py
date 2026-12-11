from typing import List, Dict, Callable
# task is to write a func ti simulate a simple atm system. the func will allow checking the account balance,depositing funds and withdrawing funs with
# error handling for insufficient balance


balance: float = 0

def get_balance() -> str:
    return str(balance)

def deposit(num) -> str:
    global balance
    balance += num
    return str(balance)

def withdraw(num) -> str:
    global balance
    if balance >= num:
        balance -= num
    else:
        return "not ehough money on balance"
    return str(balance)

def atm(command: str) -> str:
    diff = command.strip().split()
    if not diff:
        return "worng command"
    op: str = diff[0].lower()
    operations: Dict[str, Callable[..., str]] = {
        "balance": get_balance,
        "deposit": deposit,
        "withdraw": withdraw,
    }
    act = operations.get(op)
    if act is None:
        return "wrong command"
    if op == "balance":
        return act()
    if len(diff) < 2:
        return "u should text operation and amount"
    try:
        amount: float = float(diff[1])
    except ValueError:
        return "amount must be a number"
    if amount <0:
        return "amount cant be more or equal to 0"

    return act(amount)

while True:
    user_input = input("your op and amount: ")
    if user_input.strip().lower() == "exit":
        break
    print(atm(user_input))
