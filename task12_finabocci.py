# we need to write a program to generate the fibonacci sequence for uo to a specified number of terms
# output the fibonacci sequence & input - the number of terms user wants in the sequence

def fibonacci(term):
    curr_term = 1
    prev_term = 0
    second_prev_term = 0
    count = 0

    while count < term:
        print(curr_term)
        next_term = prev_term + curr_term
        second_prev_term = prev_term
        prev_term = curr_term
        curr_term = next_term

        count +=1
    return curr_term


term = int(input("the number of terms you want to see in your sequence: "))

result = fibonacci(term)

print(result)
