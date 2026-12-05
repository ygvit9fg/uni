# here I just repeat all task that I forget or if I want to improve solving
# # also I try to provide full explanation as I understand this task from my side for me

def dict_of_squares(num: int)-> dict: # so, we have int as input and we need to create sequence each element of which will be the key in dict,
    result_dict = {}                  # and the value of the key have to be exactly the same key's number in square (if key 2 its value will be 4 and etc)
    for n in range(1, num+1):         # So I made a range started from 1 and ended in inout+1 (because we count from 0). so we have range 1 2 3 n, num+1
        result_dict[n] = n**2         # it means that for 1 from that sequence, result_dict[key n (so now is 1)] equals to 1**2. Actually we dont have key 1
    return result_dict                # by default , but as I understand when we refer on some [n] in dict (when we do <list_name>[n] its always refering on the key value in that dict),
                                      # so when we refer to some dictionary's [n], we automaticly create that n if there is no n mathed. AND HERE IS THE DIFF with lists for ezample
num = int(input("enter your number: ")) # because in lists or sets , when you u refering to the uknown value it will provide u an error, in dict, if u refer to new, uknwon key, u will generate it
print(dict_of_squares(num))

def union(*args)->set: # so here I need to build a func that takes diff iterate objects liek lists, dict, tuples and etc and return set through union
    result = set()     # first I initialized the result as a set in which then I packed arg from args
    for arg in args:   # just one moment - I use update instead of .append(), because u have to use .update method with sets
        result.update(arg)

    return result
# or
def union2(*args)->set:
    return set().union(*args) # its the same, just use default python funcr

print(union([1,2], {3, 4}, (6, 7)))
print(union2([1,2], {3, 4}, (6, 7)))

def intersect(*args)-> set: # so here the same task but jsut with intersection. so here I initialize result as a set with first el of the args by default
    result = set(args[0])   # because if we will inersecrt anything with empty set, answer will be empty set.
    for arg in args[1:]:    # here I use arg from args and start from the second element, because I already have first el in my result set
        result.intersection_update(arg) # here I use .intersection_update() - its a python method which is used to initialize intersection and update set
                                        # at the same time
    return result

print(intersect([1, 2], {6, 8}, (3, 5)))
# remember - .intersection_update() , .union()
