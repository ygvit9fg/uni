# lists - mutable, ordered collection
some_numbers = [1, 0, 4, 124, 2, 10, 7, 6, 11]
for i in some_numbers[::2]:
    print(i)

#sort
some_numbers = [1, 8, 13, 0, 4, 2, 3, 1341, 42123, 342]
some_numbers.sort()
print(some_numbers) # output - [0, 1, 2, 3, 4, 8, 13, 342, 1341, 42123]

#len()
print(len(some_numbers)) # output - 10

#extend() - this method allows y to add all the items from another iterable object, for example, from another list of string
some_list = [1, 2, 3]
some_srt = "abc"
some_list.extend(some_str)
print(some_list) # output - [1, 2, 3, a, b, c]

#count() jsut count how many times smth appears in the list
x = 1
some_list = [1, 1, 3, 4, 6, 7, 1, 3, 1]
print(some_list.count(x)) # output - 3

#pop - allows the items from a lust to be removed and retirned using the given index. If an index isnt specified, pop removes and
                                            #returns the last item in a list. this method allows a list to be used as a stack
my_stack = [1, 2, 3]
my_stack.append(4)
my_stack.append(5)
print(my_stack.pop()) # result: 5
print(my_stack.pop()) #         4
print(my_stack)       #         [1, 2, 3]

# list comprehensions
# at first it might seen like an optical solution:
n = int(input("Input int num: "))
even_numbers = []
for i in range(1, n):
    if not i % 2:
        even_numbers.append(i)
print(even_numbers)
# but with list comprehension we can write it way more easier:
n = int(input("input int num:"))
even_numbers = [i for i in range(1, n) if not i % 2]
print(even_numbers)
#syntax looks like this: new_list = [expression for item in iterable if contidion == true]
