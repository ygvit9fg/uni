# sets - unordered collection of UNIQUE elements. the element of a set are enclosed in curly braces{}, sets are nutable and heterogenous and dynamic
# u cant create an empty sey using curly braces{}
# so sets are mutable, unordered, hetorogenous, iterable but they cant contain duplicates
my_set = set((1, 113.5, True, "Some string"))
print(type(my_set)) # <class 'set'>

my_set = {1, 113.5, True, "Some str"}
print(type(my_set)) # <class 'str'>

my_set = {} # you will not receive set if you initialize it by empty brackes
print(type(my_set)) # <class 'dict'>
#but, u can use set() func even with nothing inside:
my_set = set()
print(type(my_set)) # <class 'set'>
# this is because "{}" brackets are also used to initialize dictionaries
my_set = set([1, 2, 3, 4, 5, 2, 1, 5])
print(my_set, type(my_set)) # <{1, 2, 3, 4, 5}> <class 'set> - no duplicates

#sets are iterable, but there is no access to the elemnts
for item in my_set:
    print(item)
# but:
 print(my_set[1]) # >>> TypeError
# u can also check the membership and lenght of a set
if 1 in my_set:
    pass
print(len(my_set)) # 5

# u can get a hash value for this obj, because tuple is am immutable:
some_tuple = (1, 2, 3)
print(hash(some_tuple)) # 34013798402383415209414
# for example, i cant get a hash value from a list:
some_list = [1, 2, 3]
print(hash(some_list)) # >>>TypeError

# SET OPERATIONS:
# union
s1 = {"a", "d", "h"}
s2 = {"n", "b", "c", "d"}
s3 = {"c", "d"}
union = s1 | s2 | s3
print(union) # or another wat to do this: union = s1.union(s2, s3)
#For both variants, the resulting set comtains all the elements from s1,s2,s3 without duplicates:
# {'h', 'a', 'n', 'b', 'd', 'c'}

#intersection
s1 = {"a", "d", "h"}
s2 = {"n", "b", "c", "d"}
s3 = {"c", "d"}
my_intersection = s1 & s2 & s3 # or another way: my_intersection = s1.intersection(s2, s3)
print(my_intersection) # the result set contains the elements presented in each set:
# {'d'}

#difference
s1 = {"a", "d", "h", "j"}
s2 = {"n", "b", "c", "d"}
s3 = {"c", "d"}
my_difference = s1 - s2 - s3 #from left to right, (s1 -s2) -s3, s1 -s2 => (only d in both, so we delete it) --> s1 = {"a", "h", "j"}
                             # the, s1 - s3 , in s3 there is nothing that also is in the s1, so s1 keep {"a", "h", "j"} (in output order is not fixed in sets)
print(my_difference) # the resulting set contains items from the first set that are not present in the other sets:
# {'h', 'j', 'a'}

#update
s1 = {"a", "d", "h", "j"}                                                                                                                               $
s2 = {"n", "b", "c", "d"}                                                                                                                               $
s3 = {"c", "d"}

s1.update(s2, s3)
print(s1) # {'d', 'a', 'h', 'b', 'k', 'n'}
# the update method changes the value of the original set to the inopn with the specified sets

# add and remove
s1 = {"a", "d", "h"}
s1.add("some str")
s1.remove("a")
print(s1) # {'d', 'h', 'some str'}
s1.clear()
print(s1) # {}
