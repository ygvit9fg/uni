# we need to write a func to calc and return the area of a circle, given the radius as an int input
# tre result should be float rounded  to four decimal places
PI = 3.14
def area(num):
    num **= 2
    return PI * num

num = float(input("radius: "))
result = area(num)

print(f"result: {result:.4f}")
