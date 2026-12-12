# task is to write a func that count how many times input num appers in other input num.
# like for 717 and second input num 7 output should be ==> 2
def rdcounter(fnum: int, snum: int) -> int:
    counter = 0
    if snum < 0:
        return "error"
    fnum = abs(fnum)
    if fnum == 0:
        return 0
    match = 1 if (fnum % 10) == snum else 0
    return match + rdcounter(fnum // 10 , snum)

fnum = int(input("fnum: "))
snum = int(input("snum: "))
print(rdcounter(fnum, snum))
