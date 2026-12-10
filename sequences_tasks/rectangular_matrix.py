from typing import List, Callable, Dict

# so task is to write a prigram tha thakes as inout a rectangular matrix represented as a sequence of strings
# after the last line of the matrix, there will be a line containing only yhe word 'end' without quotes
# the program sould output a matrix of the same size, where each element at position (i, j) equals the sum of the elemets of the original matrix at
# poitions (i-1, j), (i+1, j), (i, j-1), (i, j+1).For elements at the edges of the matrix, the neighboring element from the opposite side of the matrix
# should be considered. if a matrix has only one row or column, each element should be considered its own neightbor in the corresponding direction
# example:
#   9 5 3              3  21 22
#   0 7 -1    output1: 10 6  19      or input2: 1       output2: 4
#  -5 2 9              20 16 -1                 end
#   end

def matrix() -> List[List[int]]:
    words: List[List[int]] = []
    while True:
        ch = input().strip()
        if ch == "end":
            break
        if not ch:
            continue
        rows = [int(num) for num in ch.split()]
        words.append(rows)

    row = len(words)
    if row == 0:
        return []
    cols = len(words[0])

    final: List[List[int]] = []
    for i in range(row):
        new_row: List[int] = []
        for j in range(cols):
            up = words[(i - 1) % row][j]
            down = words[(i + 1) % row][j]
            left = words[i][(j - 1) % cols]
            right = words[i][(j + 1) % cols]
            new_row.append(up + down + left + right)
        final.append(new_row)
    return final

for row in matrix():
    print(*row)
