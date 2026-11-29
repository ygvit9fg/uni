#lists

#Faster
my_list = [1, 2, 3, 4]
# Slower
my_list = list((1, 2, 3, 4))

#the append() method adds an element to tthe end of the list in O(1) average time(amortized)
my_list.append(4)

#Faster and more readable
squares = [i**2 for i in range(10)]
#Slower
squares = []
for i in range(10):
    squares.append(x**2)

# if I need to check membership, I should do it via set, membership tests in sets are working with O(1) speed. O(n) is lists, for example
my_set = {1, 2, 3}
exists = 1 in my_set # O(1)

# slicing a list creates a new list and has O(k) time complexity, where j is the length of the slice

# sorting a list is O(n log n). I should sort one time and reuse it

# built-in functions like sum() min() max() and methods like count() are faster than they equivalent in python code

#sets

#use literals for faster creation
my_set = {1, 2, 3}

#use add() method , it runs on O(1)
my_set.add(4)

#again, set comprehensions
squares = {i**2 for i in range(10)}
# is better and faste and readable, than:
squares = set()
for i in range(10):
    squares.add(i**2)

# avoid duplicates
my_set = {1, 1, 1, 2, 3} # results in {1, 2, 3}, it spended time by removing these duplicates

# set operations such as union, intersection, diffrence, and symmetric dufference are optimized for perfomance

# use built-in intersection(), difference(), symmetric_difference are efficient for set operations

# Dictionaries

# use dictionary literals for faster creation
# fast:
my_dict = {'a': 1, 'b': 2, 'c': 3}
# slower:
my_dict = dict(a=1, b=2, c=3)

# use setdefault() method for set a default value for a key if doesnt exist
my_dict.setdefault('age', 18)

# again use dictionary comprehensions to create dictionaries:
# faster and more readable:
squares = {x: x**2 for x in range(10)}
#slower:
for x in range(10):
    squares[x] = x**2



#use get method for safe access
