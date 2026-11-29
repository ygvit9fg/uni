array = [1, 2, 3, 4, 5] # creation and initialization
element = array[0] #accessing elements - accessing "1" from array

array[1] = 10 # list modifying - here I changed second elemnt "2" on "10"

for element in array: #Traversal - iteratin through all elements in an array
    print(element)

array.insert(2, 99) #insertion = adding an element at a specific position (often involves shifting elements)
                                                                        # here I inserted 99 at index 2

del array[2] # deletion - removing an elemnt from a specific position (often involves shifting elements)
                                                                        # here I deleted element at index 2
index = array.index(10) #searching - finding the index of an element
                                                                # in an array. here I found the indext of elmnt 10
array1 = [1, 2, 3] # Concatenation
array2 = [4, 5, 6] # combining two or more arrays into one, output : [1, 2, 3, 4, 5, 6]
combined = array1 + array2

array = [1, 2, 3, 4, 5] # slicing - dividing an array into multiple sub-arrays
sub_array1 = array[:3] # first 3 elements
sub_array2 = array[3:] # remaining elemtns

array_copy = array.copy() # copying - creating a copy of an array

length = len(array) # finding length - determining the number of elements in an array

array.append(6) # rezising. adding and element to the end of the array
array.pop()     # removing the last element

array1 = [1, 3, 5] #merging
array2 = [2, 4, 6] # merging two sorted arrays into one sorted array
merged = sorted(array1 + array2) # merging and sorting
