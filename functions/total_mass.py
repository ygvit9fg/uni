from typing import List, Callable, Dict

# task is to write a func that calculates the total mass of several objects based on their materual and volume. Each object is represented as a str
# containing a material symbol and a volume in cubic centineters. the func will determine the mass using predefined material densities, sum all masses, and
# return the total rounded to two decimal places

gold = 19.32
silver = 10.49
copper = 8.96

# formula = mass(g) = volume*density for each obj, sum all masses and print total rounded to 2 decimals
def gold_mass(num) -> float:
    return num * gold
def silver_mass(num) -> float:
    return num * silver

def copper_mass(num) -> float:
    return num * copper


def calculate(values: str) -> str:
    parts: List[str] = values.strip().split()
    if not parts:
        return "0.0"

    operations = {
        "g": gold_mass,
        "s": silver_mass,
        "c": copper_mass,
    }
    sum:float = 0.0
    for part in parts:
        char: str = part[0].lower()
        act = operations.get(char)
        if act is None:
            return "unknown"
        try:
            volume: float = float(part[1:])
        except ValueError:
            return "invalid volume"

        sum += act(volume)

    return str(round(sum, 2))

values = input("your values: ")
print(calculate(values))
