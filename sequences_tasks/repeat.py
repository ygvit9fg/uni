## its a trash file, nothing interesting here, I just come here when I want to repeat some tasks and practise or maybe warm up a little bit
## Im jsut to lazu to not include this file for git


from typing import Dict, List, Callable
# I want to repat water.py
glass = [
    ['H','H','W','O'],
    ['H','W','O','W'], # glass = [[....], [....], [....]]
    ['H','H','O','O']
]
density_chart: Dict[str, float] = {'O': .80, "H": 1.36, "W": 1.00, "A": .87}
flattered_glass: List[str] = []
for row in glass:
    for el in row:
        flattered_glass.append(el) # flattered_glass = ['H', 'O', 'H', 'W' and etc..]

for i in range(len(flattered_glass)):
    for j in range(i + 1, len(flattered_glass)):
        if density_chart[flattered_glass[i]] > density_chart[flattered_glass[j]]:
            flattered_glass[i], flattered_glass[j] = flattered_glass[j], flattered_glass[i]
rows = len(glass)
cols = len(glass[0])
sorted = []
index = 0
for i in range(rows): # i in 0, 1, 2
    row = []
    for j in range(cols): # j in 0, 1, 2, 3
        row.append(flattered_glass[index])
        index += 1
    sorted.append(row)
for row in sorted:
    print(row)

## I want to repeat counting frequency task

def counting(input_list: List[int]) -> Dict:
    frequency_dict = {}
    for el in input_list.lower():
        if el in frequency_dict:
            frequency_dict[el] += 1
        else:
            frequency_dict[el] = 1

    return frequency_dict
####
####
glass = [['H', 'H', 'W', 'O'],['H', 'W', 'O', 'W'],['H', 'H', 'A', 'O']]
density_chart: List[str, float] = {'O': .80 , "H": 1.36, "A": .87, "W": 1.00}
flattered_glass: List[str] = []
for i in glass:
    for j in i:
        flattered_glass.append(j)

for i in range(len(flattered_glass)):
    for j in range(i+1, flattered_glass):
        if density_chart[flattered_glass[i]] > density_chart[flattered_glass[j]]:
            flattered_glass[i], flattered_glass[j] = flattered_glass[j], flattered_glass[i]

rows = len(glass)
cols = len(glass[0])
sorted: List[str] = []
index = 0
for i in range(rows):
    row: List[str] = []
    for j in range(cols):
        row.append(flattered_glass[index])
        index += 1
    sorted.append(row)

for row in sorted:
    print(row)

###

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
