# tuple - immutble, ordered collection (heterogeneous)
empty_tuple = ()
int_tuple = (1, 2, 3, 4, 5)
mixed_tuple = (1, "two", 3.0, (4, 5))
implicit_tuple = 1, 2, 3
single_element_tuple = (1,)
# you cant change tuple`s elements
my_tuple = 40, 56.5, 90
print(my_tuple) #output - (40, 56.5, 90)
print(*my_tuple)# output -  40, 56.5, 90

# in fact , there is only one tuple , only one object, and variables will be connected to the same object in memory:
x = (1, 2, 3)
y = (1, 2, 3)
print(x == y)
print(id(x), id(y)) # 2738724931428 2738724931428
# u can also verify using the "is" operator whether two variables point to the same object is critical for your application
print(x is y) # True

#for example, if u use "is" with lists, the result will be diff, because lists are mutable type:
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)
print(id(a), id(b)) # 2238724931428 2294402583201
print(a is b) # False

# BUT! its really important to know that immutable objects with the same value are not always the same object in memmory
