# task is to write a func that separate similar letter in input words through " and " like if we have "xxyy" in input, output should be:
# "x and xy and y" and etc.
def add_and(word: str) -> str:
    if word == "":
        return "empty"
    if len(word) < 2:
        return word
    if word[0] == word[1]:
        return word[0] + " and " + add_and(word[1:])
    return word[0] + add_and(word[1:])

word = input("word: ")
print(add_and(word))
