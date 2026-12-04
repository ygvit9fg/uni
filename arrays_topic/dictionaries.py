# dictionary - mutable collection of key-value pairs, defined using {}, unordered, heteregoneous keys and values, dynamic, iterative
d = {
    "name": "Filip",
    "age": "32",
    "is_registered": False,
    "rate": 6.7,
    "score": 200,
    "linked_ids": [1, 45, 98]
}
print(d, type(d)) # ouput:  {'name': 'Filip', 'age': '32', 'is_registered': False, 'rate': 6.7, 'score': 200, 'linked_ids': [1, 45, 98]}
                            # <class 'dict'>
# also can be created by dict()
d2 = dict([(1, "foo"), (10, "bar")])
print(d2) # output - {1: 'foo', 10: 'bar'}

#dicionary items can be accessed by a key:
d3 = {"name": "Jhonathan", "surname": "Carten", "age": 18}
name = d3["name"]
print(name) # output - Jhonathan
# u can laso update and remove:
d3["age"] = 19
age = d3["age"]
print(age) # output - 19
del d3["name"] # remove a PAIR by a key "name"
print(d3) # output - {'surname': 'Carten', 'age': '19'}

#iteration:
for pair in d3:
    print(pair) # output will be like: surname
                                    #  age
# if we need to itrate wik values, we can do:
for pair in d3.items():
    print(pair)        # output ('surname', 'Carten')
                       #        ('age', 19)

# Dictionary methods
# get()
print(d3.get("surname")) # output - Carten

# dont forget about .values()

#items()
for pair in d.items():
    print(pair) # I showed it already

# u can iterate ONLY keys by .keys() or ONLY values by .values()
# update() - update() takes abother dictionaru or some collection of key-value pairs as an argument and updates all
# matching pairs in the origimal dictionary

blank_d = {
    "name": "",
    "age": 0,
    "is_registred": False
}
d.update(blank_d)
print(d)
#output - {'name': '', 'age': 0, 'is_registered': False, 'rate': 6.7, 'score': 200, 'linked_ids': [1, 45, 98], 'is_registred': False}
