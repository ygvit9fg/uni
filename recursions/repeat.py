#here I just repat tasks to remember some things or algs
from typing import List, Dict, Callable, Any, Tuple

def sorting(value: List[Any]) -> list:
    clear_list = []
    for el in value:
        if isinstance(el, (tuple, list)):
            clear_list.extend(sorting(el))
        else:
            clear_list.append(el)
    return clear_list

value = [1, 2, 3, 4, 5, [6, 7, (8, 9, 10)]]
print(sorting(value))
