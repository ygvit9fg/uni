from typing import List, Tuple, Union
# task is to rwit a func that cound els dispite of the nested sequences like if we have [1, 2, 3 [4, (5, 6, 7)]] - otpust should be
# 1 + 2 + 3 + 4 + 5 + 6 = 21
def seq_sum(sequence: Union[List, Tuple]) -> int:
    total = 0
    for ch in sequence:
        if isinstance(ch, (list, tuple)):
            total += seq_sum(ch)
        else:
            total += ch
    return total

sequence = [1, 2, 3, [4, 5, (6, 7)]]
print(seq_sum(sequence))
