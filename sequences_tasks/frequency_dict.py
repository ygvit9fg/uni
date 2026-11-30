# goal is to write a func that calculates and displays the frequency of each character in given string , ingroring case sentivity
# each char is the key and value is its frequency, return dict
def frequency(str):
    frequency_counter = {}
    for ch in str.lower():
        if ch in frequency_counter:
            frequency_counter[ch] += 1
        else:
            frequency_counter[ch] = 1
    return frequency_counter
