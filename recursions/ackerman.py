# task is to crate a func that is doing ackerman function
# in two words, ackerman function is doing next several things: when we have two non negative nums like ackerman (or A) A(a, b)
# and it will return one concrete num. If a = 0 -> we return b + 1 ; if a > 0 AND n = 0 --> we return m-1 and n=1 , if a>- AND b>0 --> we call func inside the func
# for example, A(1, 2) => A(0, A(1,1)) => A(1, 1) = A(0, A(1, 0)) => A(1, 0) = A(0, 1) = 1+1 = 2 ==> A(0, 2) = 2 + 1 = 3 ==> A(0, 3) == 3+1 = 4 . Like that
def ackerman(a: int, b: int) -> int:
    if a == 0:
        return b+1
    elif a > 0 and b == 0:
        return ackerman(a-1, 1)
    elif a > 0 and b > 0:
        return ackerman(a-1, ackerman(a, b-1))

a_str, b_str = input("your numbers (sep by space): ").split(" ")
a = int(a_str)
b = int(b_str)

print(ackerman(a, b))
