# concatenation
str1 = "Hello"
str2 = "Guys"
result = str1 + " " + str2
print(result) # Hello Guys

# using += operator
str1 = "Hello"
str1 += " G uys"
print(str1) # "Hello Guys" , += operator appends a string to an existing str variable

# using .join() method, this method is useful fir concatenating a list of strings with a speified delimiter
words = ["Hello", "Guys"]
result = " ".join(words)
print(result) # Hello Guys

# using the fornat() method, it allows more complex str formatting
str3 = "Hello"
str4 = "abc"
result = "{} {}".format(str3, str4)
print(result) # Hello abc

# using formal literals f-str
str6 = "Hi"
str7 = "world"
result = f"{str6} {str7}" # f-strs provide a way to embed expressions inside strings litersl using {} squares
print(result) # Hi world

# using the % operator, this is an older method in python
str5 = "hello"
str8 = "world"
result = "%s %s" % (str5, str8)
print(result)

# len() finc is is used to get the length of a string
str = "hello words"
length = len(str)
print(length) # 11

# substring extraction or slicing [start:end], start - starting index(include) & end - ending index(exclude)
string = "Hello guys world abc"
substring = string[6:] # guys world abc
substring2 = string[6:7] # g
print(substring, substring2, sep="\n")
# case convertions
sttr = "Hello WorlD"
upper_case = sttr.upper() # HELLO WORLD
lower_case = sttr.lower() # hello world
title_case = sttr.title() # Hello World , even if I have "D" in title case it will change on "d", on;y start letter become upper
print(upper_case, lower_case, title_case, sep="\n")
#trimming
text = "    Really bad, really          "
strip_text = text.strip()
print(f"'{strip_text}'") # ouput - 'Really bad, really'

txt = "---Hello, World!--"
strip_txt = txt.strip("-")
print(f"'{strip_txt}'") # output - 'Hello, World!'

# We also can strip by multiple chars
txtt = "--**-Hello, Wrold!****_---_--**___"
strip_txtt = txtt.strip("*-_")
print(f"'{strip_txtt}'") # output - 'Hello, World!'

# splitting (.split()). splitting a string involves duviding it into substrings on a specified delimiter or pattern
# this operation commonly used in prog to tokenize text, parse data and extract relevant information from strings. really useful for ctf tasks

#basic case
tekst = "Hello, World!"
split_tekst = tekst.split() # here, () is default delimetr (whitespace)
print(split_tekst) # output - ['Hello', 'World!']

#splitting with a specific delimiter
tekst2 = "apple,cherry,orange"
split_tekst2 = tekst2.split(',')
print(split_tekst2) # output - ['apple', 'cherry', 'orange']

# limitimng the number of splits
tekst3 = "banana,apple,orange,kiwi,grapes"
split_tekst3 = tekst3.split(',', 2)
print(split_tekst3) # output - ['banana', 'apple', 'orange,kiwi,grapes']

#splitting lines in a multi-line str
tekst4 = "Hello\nWorld\nAbc\nDef"
split_tekst4 = tekst4.split('\n')
print(split_tekst4) # output - ['Hello', 'World', 'Abc', 'Def']

#splitting a str into characters, use list()
tekst5 = "good morning"
split_tekst5 = list(tekst5)
print(split_tekst5) # output - ['g','o','o','d',' ','m','o','r','n','i','n','g']

# replacing
string = "Andry Garfield"
replaced = string.replace("Andry", "Ura") # output - Ura Garfield
print(replaced)

# searching
string = "Hello Ura Borisov"
index = string.find("Ura") # outpu - 6
print(index) # why 6? because find func will find the index where the word in brackets starts. (in python we count fron 0)

# hard part

#string formatting slice([start], [stop], [step])
text = "hello, {}. Welcome to {}!"
formatted_text = text.format("Ura Borisov", "Holywood")
print(formatted_text) # output - hello, Ura Borisov. Welcome to Holywood!

# examole with positional formatting via slices
text = "The {0} is {1} years old"
formatted_text = text.format("cat", 5)
print(formatted_text) # output - The cat is 5 years old

# example with reordering positions via slices:
text = "{1} is the capital of {0}"
formatted_text = text.format("Uzbekistan", "Tashkent")
print(formatted_text) # output - Uzbekistan is the capital of Tashkent

# named formatting
text = "hello {name}. Welcome to {place}!"
formatted_text = text.format(name="Alice", place="Missisipi")
print(formatted_text) # output - hello Alice. Welcome to Missisipi!

# example with named formatting and dictionary unpacking
data = {"name":"Ura", "place": "Holywood", "surname": "Borisov"}
text = "Hello, {name} {surname}! Welcome to {place}!"
formatted_text = text.format(**data) # here we use data from "data" in our text variable
print(formatted_text) # output - Hello Ura Borisov! Welcome to Holywood!

# format specifies
number = 1488
formatted_text = "we spent {:d} dollars on that pc".format(number)
print(formatted_text) # output - we spent 1488 dollars on that pc

# an exaple with width and alignment:
text = "|{:10}|{:>10}|".format("left", "right")
print(text) # output - |left  |  right|, here "|" jsut for better understanding. "{:10}" means width in 10 symbols, and by default its leveling
            # by left side (line {:<10}) , so {:>10} means: width - 10 symbols, and leveling by the right side

#an example with zero panding:
number = 52
formatted_text = "the nuber is {:05d}".format(number)
print(formatted_text) # output - the number is 00052. here "5" is number of symbols and number before (here is 0) means the numbers for fill the empty spaces
                      # and as we already have 52 (2 symbols), it will write additional 3 zeros

# example that combine positional and named formatting
text = "Hello, {0}. You have {num} new messages"
formatted_text = text.format("Alice", num=5)
print(formatted_text) # output - Hello, Alice. You have 5 new messages

# an example with percentage
accuracy = 0.6752
formatted_text = "Accuracy: {:.2%}".format(accuracy) # here, ":.2f" means: ":" - start specification inside {} ;
                                                     # ".2" - leave 2 number AFTER the dot . ; "%" - percent
print(formatted_text) # output - Accuracy: 67.52%

# nested formatting
text = "the value is {0:.{1}f}"
formatted_text = text.format(3.14159, 2) # here {0:.{1}f} means that number of symbols after "." is dynamicaly based though second argument
                                         # "0" here is index of the first element and "{1}" is used for the second argument
                                         # and we have like a "{0:.2f}"(because our second argument is 2), and now we just formt it with 2 symbols after the "." sign
print(formatted_text) # output - the valuse is 3.14
print(text.format(3.14159, 1))  # the value is 3.1
print(text.format(3.14159, 3))  # the value is 3.142 # its automaticly rounded

# reversing
string = "Dlrow OlleH"
reversed_string = string[::-1]
print(reversed_string) # output - HellO worlD

#joining

elements = ["apple", "banana", "grapes"]
joined_str = ", ".join(elements) # it glue together each element through comma
print(joined_str) # output - apple, banana, grapes
