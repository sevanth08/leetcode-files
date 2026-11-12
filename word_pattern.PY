"""
WE NEED TO CHECK IF THERE IS A PATTERN BETWEEN THE FIRST STING AND THE SECOND LIST STRING

PATTERN = 'ABBA'
S = 'CAT DOG DOG CAT'

"""
#approach1

pattern = input("enter the str pattern: ")
s = input("enter the string: ").split()
used_words = set()
mapping = {}
if len(pattern)!=len(s):
    print(False)
else:
    for i,word in enumerate(s):
        letter = pattern[i]
        if letter in mapping:
            if mapping[letter] != word:
                print(False)
                break
        else:
             if word in used_words:   
                print(False)
                break
             mapping[word] = letter
             used_words.add(word)
    else:
        print(True)