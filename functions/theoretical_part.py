 # functions basics
 # u use functions to minimize your code lenght, make it more readable and simple, and also comfortable
# to create a func u need to write "def"<name>(value): , also people write it like this: def func(input)->int:, if they know what function should return
# if u dont know about returning type, or even what function should return, u can ignore "->" and "return", and your function will be the same, but it will
# return its default value "None". None is the representation of "nothing" in python

# First class objects:
# in python everything is an object, so that is why functions are also first-class entities, as same as variables, types, objects or values
# for example u can point (I say point because in python variables is just a pointer by itself, I mean, it points on some data segment where the value is containing)
# u can point of function in variable as same as any other data type like int float str , lists etc.:
def square(x):
    return x**2
square(5) # output will be 25
my_func = square
my_func(7) # output will be 49

# as we mentioned, everything is an object in python, so thats why u can passing functions as arguments un other functions:
def apply_func(func, *args):
    result = []
    for arg in args:
        result.append(func(arg))

    return results
apply_func(square, 3, 5, 6) # use square as inoyt argument, output - [9, 25, 36]

# u can also store funcs in data structures:
def cube(x):
    return x**3
func_mapping = {'square': square, 'cube': cube} # store functions in a dict
func_mapping[square](6) # output - 36
func_mapping[cube](2) # output - 8

# required arguments: means that if your func apply 2 arguments for calculation, you have to provide 2 required args when u call it
# optional arguments: its the opposite, u can set arg by default, like:
def sum_number(a, b=1):
    return a+b          # now u can use only one arg when you will call sum_number()

## Positional and Keywords:
# positional - to a tuple with one asterisk symbol
#  keywords - to a ductuinary with two asterisk symbols (asterik is *)
#  usually, positional arument names - args, keywords - kwargs
def show_arguments(*args, **kwargs):
    print(f"args: {args}; kwargs: {kwargs}")
show_arguments(1, 'name', arg1=[1, 2, 3], arg2='value')
# output - args: (1, 'name'), kwargs: {'arg1': [1, 2, 3], 'arg2': 'value'}

# u can also work with args as with a tuple and with kwargs as with the dictionary:
def show_arguments(*args, **kwargs):
    print(*args[1:-1])
    print(**kwargs['name'])
show_arguments(1, 'name', 'value', 10, name='arg1', arg2='Tom')
#output: ('name', 'value')
#        arg1

# u can also unpack argument by doing everyyhing reversed:
def show_unpacked_arguments(a, b, c, d, e):
    print(a, b, c, d, e)
list_of_args = [1, 2, 'name'] # here a, b, c will point on 1, 2, name respectively
key_value_args = {'e': 'value', 'd': 3} # and as we work with dict, we have to use it only through key, thats wy we set e and d
show_unpacked_arguments(*list_of_args, **key_value_args)
# output - 1 2 name 3 value

# u can specify a set of arguments that can be positional only with a / symbol. And with a single asterik, * are keyword-only parameters
def foo(pos1, pos2, /, pos_or_kwd1, pos_or_kwd2='default', *args, kwd_only1, kwd_only2='default', **kwargs):
    print(
        f"pos1={pos1}" # here, everything that located before the "/" sign is have to initialized by order,
        .              # *args - collect useless arguments in tuple, kwd_only1, kwd_only2-'default' - only named
        .              # after *args, everything have to be initialized through '<name>=' nad are mandatory, if they dont have default value
        .              # **kwargs - collect useless named arguments in dictionary

    )

# lambda functions - is an anonymous function to a singe expression that is too small for a common func
# syntacsys: lamnbda arg1, ..., argN: <statement> (with aruments) and lambda: <statement> without arguments
#for example:
def sum_number(a, b):
    return a + b
# with lambda we can rewrite it into:
sum_number_lambda = lambda a, b: a + b
sum_number_lambda(2, 3) # 5

#map(function, iterable) - map returns an iterator that applies a func to every item of the iterable:
nums = [48, 6, 9, 21, 1]
square_all = map(lambda num: num**2, nums)
list(square_all) # [2304, 38, 81, 441, 1]

#filter - returns an interator from elements of the iterable for which the function returns True.
#but there is  difference:
#filter(function, iterable) is equivalent to [item for item in the iterable if function(item)]
#filter(None, iterable) is equivalent to the condition [item for item in the iterable if item]
nums = [48, 6, 9, 21, 1, 35, 16, 12, 0, -1]
list(filter(lambda num: num%2==0, nums)) # output - [48, 6, 16, 12]

list(filter(None, nums))# output - [48, 6, 9, 21, 1, 35, 16, 12, -1] , 0 was removed

# I can read lambda like this: [lambda num: num%2==0, nums] - argument is NUMS, BUT IF NUMS RELY ON CONDITIONS(lambda num: num%2==0). smth like this. like nums here is where our data comes from, because lambda cant read stroke
# lambda num: num%2==0 - for all num we do num%2==0
# there is only one expression for lambda

# diff between map and filter is that filter returns an iterator from elements of the iterable for which the function return True, all falls are removed
# butt map returns an iterator that applies a function to every item of the iterable``
