#first func - goal is to take two paramters of the string type, whch are fractions with the same denominator, and returns
#a sum of expression of these frations and the resulting sum
def fractions(a: str, b: str) -> str:
    num1, den1 = map(int, a.split('/'))

    num2, den2 = map(int, b.split('/'))

    result_num = num1 + num2
    result_den = den1

    return f"{a} + {b} = {result_num}/{result_den}"

a = input("first number(through '/'): ")
b = input("second number(through '/'): ")
result1 = fractions(a, b)
print(result1)

#quick explanation - map is just a func that work like that: map(function, sequence) where "function" is what will be with the each element of the sequence
#and "sequence" is with what we are working. Here I got num1 as a numerator and den2 as a denominator. By description we know that denominators are always same
#so we just need to work with numerators, thats why I use map(func: (int) for all elements ,elements: input from a as a list because I also have .split() by the '/' sing ")

#task 2. quoter changer - qoal is to write a func that receives a string and replaces all " symbols with ' and vice versa

def quoter_changer(st):
    clean_str = ""
    for ch in st:
        if ch == '"':
            ch = "'"
        elif ch == "'":
            ch = '"'
        clean_str += ch
    return clean_str

st = input("message: ")
result2 = quoter_changer(st)
print(result2)


#task 3. finding the longest word - goal is to create a func that read word from input and analyze which one is longest and return it

def long_analyzer(st: list[str]) -> str:
    longest = ""
    for word in st:
        if len(word) > len(longest):
            longest = word
    return longest

st = input("your message: ").split()
result3 = long_analyzer(st)
print(result3)

#task 3 palindrome checker. the goal is to write a func that checks is input`s string is palindrome or not
#without any reverse functions

def is_palindrome(st: str) -> bool:
    clean_str = "".join(char.lower() for char in st if char.isalnum()) # here, clean str glue together each char from st (because of "".join()), but IF
                                                                        # char isalnum. isalnum() checks is char is digit OR word? if yes == pass

    left = 0
    right = len(st) - 1

    while left < right:

        if clean_str[left] != clean_str[right]:
            return False
        left += 1
        right -=1

    return True

st = input("message: ")
result4 = is_palindrome(st)
print(result4)

#task 5 - our goal is to write a func that accept symbols in input and we need to count each simple and provide it in ouput like:
#(how many symbols)(symbol by itself) (like for exampel inout is: aaabbddd ; output should be: 3a2b3d)

def string_compression(st):
    actual = st[0] # actual is char on which we stay now, we start form the first so we have 0 index
    count = 1      # in count we count how many similar chars we will see
    result = [] # here we collect our output

    for ch in st[1:]: # we start from first char and end in the input end
        if ch == actual:
            count +=1                       # if char in input its equal to first one => we count + 1. else: we add to "result" (how many chars we met)(what char)
        else:                               # then we again set count to 1, because char was changed, and actual become that different char that we stay on now
            result.append(f"{count}{actual}")
            count = 1
            actual = ch
    result.append(f"{count}{actual}") # also if there wil be only "aaa" in input and else method will not work, we append (3)(a) to result

    return "".join(result) # and due to description, we need to glue together each elemt of the output in result

st = input("input your text: ")
final = string_compression(st)
print(final)

def maximize(st):    # here everythin is simple, all we need is to maximize "?" sign and stay in rules of the 24-hours format. Like
    chars = list(st) # if I have ?1:?1 - I should receive 21:51 - why? because this are hours and minutes, and in 24-hours format our last
                        # symbol for hours can be 23, and 59 for the minutes (23:59) so if we have ?3:5?9 - we should receive 23:59 and etc.
    if chars[0] == "?":
        chars[0] = "2"
    if chars[1] == "?":
        chars[1] = "3" if chars[0] == "2" else "9" # here, if we have <H>?:<M><M> , we set 3 (because its maximum value), only IF FIRST <H> is 2,
    if chars[3] == "?":                        # but else: 9. why? because in the first <H> it also can be "1" insted of 2, and for the "1" we can only
        chars[3] = "5"                          # have 9 as the max number (because of the 19, next our is 20, first number is changing)
    if chars[4] == "?":
        chars[4] = "9"

    return "".join(chars)


st = input("your time (through : sing): ")
result6 = maximize(st)
print(result6)

# hard part
# here we have list of words, and if in our inputs will be some of these words but with missplelling (like 'cprrect'), our func should
# replace them on words from the list. we need to analyze chars and compare them

def reconstruct(essay):
    words = ["correct", "someone", "words", "to", "collect", "wants"]
    result = []
    for w in essay:    #my plan - I have best_word as the most matched word from input. best_match - to find the most similar to w2 word
        best_word = w  # by default I have w as the best word, because to run iteration we need to base on smth
        best_match = 0 # and zero here because now, in start of the first iteration we didnt know the best number of matches
        for w2 in words:
            if len(w) == len(w2): # here I got, if length of the w and w2 words are the same, I initialize "match". Then, for elements i in range I
                matches = 0       # compare each elemnts in w with elemnts from w2 and count matches.
                for i in range(len(w)):
                    if w[i] == w2[i]:
                        matches += 1                            # I also have porog - porog its how many errors in word can be. For exmaple if legth of
                # the word is more or equal to 6, it means that porog is len(word)-2 ()I can have 2 errors in words bigger or equal than 6 elements
                porog = len(w) - 2 if len(w) >= 6 else len(w) -1 # else, if len(word) is less than 6, I can have only one error in my word

                if matches >= porog and matches > best_match: # here, if matched symbols bigger or equal to porog AND matched symbols bigger than best_match:
                    best_match = matches        # best match become matches (because matches have the biggest similar symbols in a word)
                    best_word = w2              # and best_word is correct so we replace it to word from the list

        result.append(best_word)
    return " ".join(result) # then we just glue together words through space between each other

essay = input("enter ypur words: ").split()
result7 = reconstruct(essay)
print(result7)

# last task - convert input from roman to decimal value, its just a task frpm leetcode. So here we use associative aaray, or map, or hash-map,
# whathever, in our platfrom we will learn about it in the next topic, however, I think its not that hard. In hash-map we just have "key":value ,
# we can refer to both key and value and here I refer to the key to get the value, like in chars[st[i]]: imagine input is IX
# when it comes to chars[st[0]] --> I will get chars["I"] --. here I got "I" - is a key an its value is 1, so that is why chars["I"] == 1
def roman(st):
    chars = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }

    result = 0

    for i in range(len(st)): # for example input is "IX", it means that len(st) == 2 , so we have: for i in 0 , 1. Then, in first iterate we get:
        current = chars[st[i]] # current = chars[st[0]] --> current = chars["I"] --> current = 1. Next is next_s, here also nothing really hard:
        next_s = chars[st[i + 1]] if i + 1 < len(st) else 0 # in first iteration(0 index): next_s = chars[st[0+1]] if 0+1 < len(st) else 0 :
                                                            # its equal to: next_s = chars["X"] if 1 < 2 else 0 ==> next_s = 10

        if current < next_s: # ehre in first iteration we got: if current(1) < next_s(10): result(0) = result - current (0-1) --> we have result = -1
            result -= current
        else:                 # then here in the second iteration we got that current = 10, so if 10 < next_s(is 0 in second iteration) - its False, so else will run:
            result  += current # else: result = result(-1) + current(10) ==> -1 + 10 ==> result = 9. thats it

    return result

st = input("your roman number: ")
result7 = roman(st)
print(result7)

## IF YOU WANT RUN THIS - I RECOMMEND NOT TO RUN ALL FUNCTIONS TOGETHER. jsut use on by one and comment other, because sometimes smth confict here
