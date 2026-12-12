# task is to write a program that factors a positive int like 18 = 2* 3 * 3, for the 18, the output should be  ==> 2 3 3
def nfactors(num: int, factor:int = 2) -> list:
    if num <= 1:
        return []
    elif num%factor == 0:
        return [factor] + nfactors(num  // factor, factor)
    else:
        return nfactors(num, factor+1)

n_str = input("your num: ")
num = int(n_str)

print(nfactors(num))
