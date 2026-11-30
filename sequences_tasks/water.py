# in this task we have 2D array as a representation of glass with mixed luqids. We haave hierarchy: H->1.36, W->1.00, A->0.87, O->0.80
# so we need to put oil over alchohol, alcohol over water, water over honey. each substance has its own layer. It should look like this:
# input: H H W O    output: O O O O
#        W W O W            W W W W
#        H H O O            H H H H
def not_mixed(glass):
    density_chart = {'O': 0.80, 'A': 0.87, 'W': 1.00, 'H': 1.36}
    flattered_glass = []
    for row in glass:
        for item in row:
            flattered_glass.append(item)

    for i in range(len(flattered_glass)):
        for j in range(i+1, len(flattered_glass)):
            if density_chart[flattered_glass[i]] > density_chart[flattered_glass[j]]:
                flattered_glass[i], flattered_glass[j] = flattered_glass[j], flattered_glass[i]

    rows = len(glass)
    cols = len(glass[0])
    index = 0
    sorted_glass = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(flattered_glass[index])
            index += 1
        sorted_glass.append(row)

    return sorted_glass

glass = [
    ['H', 'H', 'W', 'O'],
    ['W', 'W', 'O', 'W'],
    ['H', 'H', 'O', 'O']
]         
result = not_mixed(glass)
print(result)
