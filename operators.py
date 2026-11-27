x = 8.3
print(x, type(x)) # float

e = 12
e *= 2
print(e, type(e)) # int

y = 12
y += 13
print(y, type(y)) # int

z=10
z *=5
print(z, type(z)) # int

f = 9.5
l = 6.7
f -= l
print(f, type(f)) # float

o = 144
o /= 4
print(o, type(o)) # float

p = 14
p %= 3
print(p, type(p)) # int

j = 5.5
j **= 2
print(j, type(j)) # float

t = 25
t //= 3          # int
print(t, type(t))

u = 0b1010                # bitwise AND and Assign - performs Bitwise AND on operands and assigns the valut to the left operand
u &= 0b0110               # The result is an integer
print(u, bin(u), type(u))

w = 0b001                 # bitwise OR and Assign - performs bitwise OR on operands and assigns the value to the left operand
w |= 0b110                # the result is an integer
print(w, bin(w), type(w))

a = 0b10101               # bitwise XOR , xor = 1 when we have different bits. like 1 xor 0 = 1 || 0 xor 1 = 1
a ^= 0b10011              # and xor = 0 when bits are the same: 1 xor 1 = 0 || 0 xor 0 = 0
print(a, bin(a), type(a))

q = 0b0101                # bitwise left shift. In left shift we just add 0 in the end. The number of 0 = on how many bits we left shift it
q <<= 1                   # for example, we have 0b100<<3 ==> result is: 0b100000. Thats it, simple
print(q, bin(q), type(q))

b = 0b0101                # bitwise right shift, a liitle bit complicate. We just add 0 in the start of our number after 0b and delete same number of 0 from the end.
b >>=2                    # for example, we have 0b100>>2 ==> result: 0b001 (add + 2 in the start and remove 2 bits from the end)
print(b, bin(b), type(b))
