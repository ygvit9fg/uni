from typing import List, Tuple, Any, Callable
# task is to delete nested sequence les from sequence and return clean variant like for example if we have [1, 2, 3, [4, 5, (6, 7)]]
# output should be [1, 2, 3, 4, 5, 6, 7]
def clear_nested(sequence: List[Any]) -> List[Any]:
    clear: List[Any] = []
    for ch in sequence:
        if isinstance(ch, (tuple, list)): # isinstance checks is the objects that comes as a first arg is in type of the second argument
            clear.extend(clear_nested(ch))  # for example, here if isinstance(ch, (list, tuple)) - means "IF ch IS list OR tuple? if true: clear.extend(clear_nested(ch)"
        else:
            clear.append(ch)
    return clear

sequence = [1, 2, 3, [4, 5, (6, 7)]]
print(clear_nested(sequence))
