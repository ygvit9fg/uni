from collections import Counter
# so I need to write a program that finds abagrams and palindromes in text. fIf there are anagrams and/or palindromes in text, the program sould display
# two different lists: one for anagrams and the other for palindromes
# anagra - act and cat, tone and note , etc
# palindrome - madam, dad, radar , and etc

anagrams = set()
palindromes = set()

def is_palindrome(word1: str) -> bool:
    return word1 == word1[::-1] and len(word1) > 1
def is_anagram(word1, word2):                       # so here, we will return True if Counter(word1) == Counter(word2) AND if word1 equals to word2. But what is Counter?
    return Counter(word1) == Counter(word2) and word1 != word2 # Counter its a dict subclass. In counter, keys - unique elements and values - ints which show how many
# times each element shows. When counter receive objects like "abcacsdwg" or list like ['cat', 'cat', 'dog'], it count elements as a key and the number they occur as a values like 'cat': 2
words = input("your text: ").split(" ") # so , its means that if there are similar Counters and word1 != word2 (elemnts in different order) - we return True because this is anagram

for i in range(len(words) - 1):     # here for i in range-1 , why -1? because we start from 0 and there is no pair for the last element if the number of elemnts is odd
    for j in range(i + 1, len(words)): # here for j start from i+1 , why +1? because we dont want to compare elemnt with itself, like cat and cat, no, we want to compare cat and dog and etc.
        if is_anagram(words[i], words[j]): # and in this sequence, if these words are anagrams , anagram set receives both of them
            anagrams.add(words[i])
            anagrams.add(words[j])

for word in words:               # and also, for word in words (words its an input variable, and we hav elements there bacause we add them through separating .split(""))
    if is_palindrome(word):      # if this word is palindrome(if this word worked through is_palindrome and is_palindorome returns True), we add this word in
        palindromes.add(word)    # palindrome set

if not anagrams or not palindromes:
    print("there is no matches")

print("anagrams: ", anagrams)
print("palindromes", palindromes)
