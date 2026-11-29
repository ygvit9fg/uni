def sorting(st):
    return sorted(set(st))
st = input("enter your words: ").split()
result = sorting(st)
print(result, type(result))
