# so we need to write a program thath calculates a basic ones complement and twos complement checksum for four binary numbers
# each containing 4 bits
# input - 4 binary numbers with 4bits in each & output - a basic ones and twos complement checksum AS BINARY numbers
# to calculate a basic checksum, we need to calculate the XOR func for all input binary numbers bit by bit
# to calculate a ones complement checksu, we need to invert the result of calc the basic checksum
# a twos complement cheksum is calculatd by applying the XOR func to the number 1 in binary and the resukt of calc the ones complement checksum

MASK = 0b1111

def basic(n1,n2,n3,n4):
    return (n1 ^ n2 ^ n3 ^4) & MASK

def one_s_c(val):
    return (~val) & MASK

def two_s_c(val):
    final = one_s_c(val) + 1
    return final & MASK

s1, s2, s3, s4 = input("4 binary numbers separates with ' ': ").split()
n1, n2, n3, n4 = int(s1, 2) , int(s2, 2), int(s3, 2), int(s4, 2)

base = basic(n1,n2,n3,n4)
c1 = one_s_c(base)
c2 = two_s_c(base)
print("result:", bin(base), bin(c1), bin(c2))
