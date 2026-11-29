# one-dimensional arrays:
array = [1, 2, 3, 4, 5] # suitable for sunple lists or collectons of items

# two-dimensional arrays
array = [[1, 2, 3], [4, 5, 6], [7, 8, 9]] # suitivale for tables, matrices, grids
print(array)

#dynamic array
array = [1, 2, 3]
print("array before: ", array)
array.append(4)
print("array after: ", array)

#associative arrays:
array = {"a": 1, "b": 2, "c": 3} # I used it in roman task from string practice, its useful when u need to access elements
print(type(array))               # by unique key rather than by position

#multi-dimensional array:
array = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]] # common in scientific computing, simulations and complex data representaions
print(array)

# jagged array:
array = [[1, 2, 3], [4, 5], [6, 7, 8, 9]] #when dealing with data structures where rows can have varying nums of elements

# sparse array:
sparse_array = {(0, 0): 1, (2, 1): 2} # and array in which most elemts have a default value(usually 0). Instead of storing all elements only
# non-default values are stored along with their positions.To efficiently store data with many empty of default values, sush as a sparse matrices

# static array:
array_static[5] = {1, 2, 3, 4, 5}; # its from C, ususally, but anyway we can use it when we have certain numbers of elemnts in array
