from typing import List, Dict, Callable
# task is to write a func ti simulate a simple atm system. the func will allow checking the account balance,depositing funds and withdrawing funs with
# error handling for insufficient balance


balance: float = 0

def deposit(num):
    global balance
    balance += num
    return str(balance)

def withdraw(num):
    global balance
    if balance >= num:
        balance -= num
    else:
        return "Error: insufficient funds"
    return str(balance)

def get_balance() -> str:
    return str(balance)

def atm(command: str) -> str:
     parts: List[str] = command.strip().split()
     if not parts:
         return "empty command"
     op: str = parts[0].lower()

     operations: Dict[str, Callable[..., str]] = {
         "deposit": deposit,
         "withdraw": withdraw,
         "balance": get_balance,
     }
     action = operations.get(op)
     if action is None:
         return "unknown operation"
     if op == "balance":
         return action()
     if len(parts) < 2:
         return f"error, {op} requires an amount"
     try:
         amount: float = float(parts[1])
     except ValueError:
         return "amount must be a num"

     if amount <= 0:
         return "error, amount must be greater than 0"

     return action(amount)

while True:
    user_input = input("operations and amounts: ")
    if user_input.strip().lower() == "exit":
        break
    print(atm(user_input))
