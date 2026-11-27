# write a program that prompts the iser to enter a series of numbers separated by spcaes. Iterate over each number and determine if its eve or odd
# using conditional statements. output the number of even numbers and the number of odd numbers

def analysis(nums):
    odd = even = 0
    for i in nums:
        if i % 2 != 0:
            odd +=1
        elif i % 2 == 0:
            even +=1
    return even, odd


nums = input("your numbers(separated by ' '): ").split()
for n in range(len(nums)):
    nums[n] = float(nums[n])

result = analysis(nums)
print(result)
