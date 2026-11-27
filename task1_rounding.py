# create a func w two paramets a and b.
# function should calculate this: (12 * a + 25 * b) / (1 + a**(2**b)). we also need to return rounded result for the second decimal place
def calc(a, b):
    result = (12 * a + 25 * b) / (1 + a**(2**b))
    return round(result)

a = float(input("a: "))
b = float(input("b: "))
print(calc(a, b))

# or just
#
# result = (12 * a + 25 * b) / (1 + a**(2**b))
# return round(result,2)
