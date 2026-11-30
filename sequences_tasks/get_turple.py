# task is to write a func that takes an integer and returns a tuple of its individual digits

def get_tuple(num):
    final = []
    for n in str(num):
        final.append(int(n))

    return tuple(final)

num = 987654323456
result = get_tuple(num)
print(result)
