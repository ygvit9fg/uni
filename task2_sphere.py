# so we need to write a program to calculate the volume of a sphere
# input - the radius of the sphere in cubic meters and output - the volume of the sphere in cubic metres
# formula for the volume ==> V = 4/3 * pi * r^3

PI = 3.14

def volume_calc(a):
    result = 4/3 * PI * a**3
    return result

a = float(input("radius: "))
volume = volume_calc(a)
print("volume is equal to: " , volume)

#crucial, from my point ov view, moment here is float(input()) - I use float() for input because input return str by default
