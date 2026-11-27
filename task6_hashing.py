# chall is to write a program that completes hashing with Kernighan and Ritches funcs for three integer numbers
# input - 3 ints & otput  - a hash as a integer. Kernighan and Ritches function for hasing includes: 1) H = 0 & 2) H = 31*H+A1 &
# 3) calculate the remainder when dividing the hash by the number 2^32 & 4) repeat the second and thirs for each susequent input number
num = 2**32
def hash_function(n1,n2,n3):
    H = 0
    for i in (n1,n2,n3):
        H = 31 * H + i
        H %= num
    return H



s1, s2, s3 = input("three numbers separted by ' ': ").split()
n1, n2, n3 = int(s1), int(s2), int(s3)
result = hash_function(n1,n2,n3)
print(result)
