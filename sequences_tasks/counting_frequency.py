# task - given a list of integers, write a program to count the frequency of each unique integer and store the results in a dict
def counting(d):
    frequency_dictionary = {}               #here I initialize empty dict to fill it out
    for num in d:                           #then, for numbers from input list, I refer to num as a key of frequency_dictionary, like
        if num in frequency_dictionary:     # if char is IN frequency_dictionary, it means that by the key of this char I will increase his amout
            frequency_dictionary[num] += 1  # ELSE, if there is no char IN dict, I initialize it with the key of that char and give him count = 1
        else:
            frequency_dictionary[num] = 1
    return frequency_dictionary

d = [1, 2, 3, 4, 4, 5, 5, 5, 5, 5, 5, 7, 8, 2, 1, 2, 2 ,3 ,5, 5, 34, 2, 1, 3]
result = counting(d)

print(result)
