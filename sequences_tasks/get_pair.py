# task is to implement  func that returns a list of tuples containing pairs of elements. the pair should be formed as in the exmaple om platfrom
# if there is only one element in the list, return []

def get_pair(l: list) -> list:
    if len(l) <= 1:
        return []
    result = []
    for i in range(len(l) - 1): # -1 because we have l[i+1]
        tmp = (l[i], l[i+1])
        result.append(tmp)

    return result

l = [1, 2, 3, 4 ,5]
final = get_pair(l)
print(final)
