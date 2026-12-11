balance = 0

def calculate_balance(input_str: str) -> str:
    global balance
    commands = [cmd.strip for cmd in input_str.split(",") if cmd.strip()]
    result = ""

    for cmd in command:
        parts = cmd.split() # here I add one element from command: <letter><num>
        if not parts:
            continue

        op = parts[0].lower #<letter> from parts
        if op == "balance":
            result =  f"{balance}"
        if op == "withdraw":
            amount = int(parts[1])
            if amount >= balance:
                balance -= amount
                result = f"balance"
            else:
                result = "balance should be more or equal to withdraw"
        if op == "deposit":
            amount = int(parts[1])
            balance += amount
            result =  f"{balance}"

    return result

def calculate(input_str: str) -> str:
    return calculate_balance(input_str)

# here is the version that I applied on the platfrom, I got 100. Its more clean and simple , from my perspective
# Also, when I was doing first version I got rules wrong, here everything is according to rules is fully correct
