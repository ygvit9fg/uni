# I need to create a func that takes a number as an arg and returns it a dictionary were the key is a number and the value the square of that number

def generate_squares(num: int)->dict:
    square_dict = {}
    for i in range(num+1):
        square_dict[i] = i**2
    return square_dict
