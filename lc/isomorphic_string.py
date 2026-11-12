"""
we need to check if the strings t,s are identical or not

s = add , t = egg
output = True

s = fjn , t = 122
output = False

"""
s = input("enter the str1: ")
t = input("enter the str2: ")
mapping = {}
used_words = set()

if len(s)!=len(t):
    print(False)
else:
    for i,char in enumerate(s):
        target = t[i]
        if char in mapping:
            if mapping[char] != target:
                print(False)
                break
        else:
            if target in used_words:
                print(False)
                break
            mapping[char] = target
            used_words.add(target)
    else:
        print(True)