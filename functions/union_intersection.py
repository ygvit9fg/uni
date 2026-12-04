# goal is to write union and intersect funcs to work with sets, funcs must accept an arbitrary number
# of args of different types: list, tuple, set. each one must return set() type
def union(*args) -> set:
    result = set()
    for arg in args:
        result.update(arg)
    return result

def intersection(*args) -> set:
    final = set(args[0])
    for arg in args[1:]:
        final.intersection_update(arg)

    return final
