# goal is to write a program that makes a pretty print of part of the multiplication table
def pmtable(row_start, row_end, column_start, column_end):
    table = []
    for r in range(row_start, row_end+1):
        row = []
        for c in range(column_start, column_end+1):
            row.append(r*c)
        table.append(row)

    return table
