# task is to create a func that receive dicts and summ up values from the same keys
def merge_dict(*args)->dict:
    result = {} # initialize final dict
    for arg in args:
        for k, v in arg.items(): # so here I refer to arg from args, then I use .items() - imtes() is a method with which I can refer to both key and value in dicts, because by default we an refer only to key in dicts
            if k in result:      # so I initialize k as a key and v as a value and refet to them, then I said if k is in the result, increase it's value by the value from key on which I stay now
                result[k] += v   # else, that key k will be with the v value, and after cycle repeats, it will be increased by value
            else:
                result[k] = v # here everything is possible because of the .items(), without it we have to initialize another variable for keys values
    return result

dict1 = {'a': 100, 'b': 200, 'c': 300}
dict2 = {'a': 1400, 'b': 900, 'c': 40}
dict3 = {'a': 1000, 'b': 120, 'c': 400}

print(merge_dict(dict1, dict2, dict3))
