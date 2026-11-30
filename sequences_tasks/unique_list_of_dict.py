# goal is to write a func that rints all the unique values if all the dictionaries in a list

def unique(dct):
    result = []
    for d in dct:
        for el in d.values():
            tmp.append(d)

    return list(set(result))





my_dict = {
    "name": "Slava",
    "age": 18,
    "gender": "man",
    "single": True,
    "second-age": 18
}
result = []
for pair in my_dict.values():
    result.append(pair)

tmp = set(result)
print(tmp)
