# we need to write a pronram taht calculates the first escape velocity on the surface of a planet based on given mass and radius
# input - radius of the planet in km and the mass of the planet in tons & output - the first escape velocity on the surface in km/per hour
# first escape velocity formula: V1 = root(G * (M/r+h)); G - a gravitation constatnt equals to 6.67 * 10^-11 ; M - mass of the planet
# r - radius ; h - the height of the body above the surface of the planet in meters

GR = 6.67 * 10**-11

def velocity_calc(a, b):
    r_m = a * 1000
    m_kg = b * 1000
    result = (GR * (m_kg/r_m)) ** 0.5
    return result

a = float(input("radius: "))
b = float(input("planet`s mass: "))

fv = velocity_calc(a,b)
print("the first escape velocity: ", fv)

# everything pretty easy here, I can mention only two things: first, we need to multiply our input by 1000, because in input mass in tons and radius is in km
# second - GR * (m_t/r_km) ** 0.5 : **0.5 here equals to square root. Because root is the degree of 1/2 by itself
