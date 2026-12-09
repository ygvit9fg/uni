# here is some info about annotation. On the platfrom we use old syntax, here I will try to understand and explain to myself both syntaxs
first: int = 100
first = 'hello' # dynamic optimization
                # but what if we want only certain type (lets  say int) for values in variable? we can use annotaions
print(first, type(first)) # but if we print it, we will succesfully receive " hello <class 'str'> "
second: int = [1, 2, 3]
print(second, type(second)) # 100 <class 'int'>
# so, annotations just make notifications for programmers, even with these notifications code will work anyway
# for example:
def add(num1: int, num2: int):
    return num1 + num2

print(add([1, 2, 3], 4)) # here we will get error, because we cant add int with list, and when we write code we can some mistakes like that,
                         # and vecause I added "num1: int " and "num2: int" , I can see in notifications in my IDE that there is wrong input type
                         # (actually I use vim and I dont have specifications to see it, but anyway, usually people use modes or specific IDEs like VScode)
# syntax:
my_list:list[int] = [1, 2, 3]
my_dict: dict[str, float] = {'num1': 1.0} # here key is str and values is float (but again, compiler doesnt read it)
my_set: set[str] = {'orange','apple', 'kiwi'}
my_tuple: tuple[int, str, bool] = (2, 'hello', True) # here we annotate tuple with 3 elements and with diff types for each
my_another_tuple: tuple[int, ...] = (1, 2, 3, 4, 5, 6, 7, 78, 23, 23, 3) # here "..." means any lenght and int means that we assume only int (but again, it will run with any chars)

# new features for annotations from python3.10+ - we can use | (OR) with annotations, for example:
def username(user_name: int | str) -> int: # we expect that user_name in inout can be str or int, and we will return it in int in this func
    return int(user_name)
def find_username(user_id: int) -> str | None: # another variant how we can use it - we can return one type OR another type from function
    if user_id == 1:        # in this case, we check user id and if its 1, we need to return "admin". So admin is str, that is why we expect that iuput in this func will be str
        return "admin"      # BUT, in our function, if we dont find 1 in inout, it means that we have to return None so it means that there is no admin, but we already expect str,
    return None             # and in this case, "|" really helps, so now we can expect None as well, because we wrote "-> str | None" that means return str OR None
