# here is some info about annotation. On the platfrom we use old syntax, here I will try to understand and explain to myself both syntaxs
first: int = 100
first = 'hello' # dynamic optimization
                # but what if we want only certain type (lets  say int) for values in variable? we can use annotaions
print(first, type(first)) # but if we print it, we will succesfully receive " hello <class 'str'> "
second: int = [1, 2, 3]
print(second, type(second)) # 100 <class 'int'>
# so, annotations just make notifications for programmers, even with these notifications code will work anyway. But sometimes different:
# for example:
def add(num1: int, num2: int):
    return num1 + num2

print(add([1, 2, 3], 4)) # here we will get error, because we cant add int with list,
