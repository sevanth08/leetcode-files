"""
if permutation of str1 in str2 then return True else False

str1 = 'ab'
str2 = 'ajdhbalkf'
output = True

str1 = 'abc'
str2 = 'mlopabca'
output = True

"""
import math
import random
str1 = input('enter string 1: ')
str2 = input('enter string 2: ')
res = []
res2 = []


#approach 1 
'''
# creating a list 
for i in str1:
    res.append(i)
for j in str2:
    res2.append(j)

# calculationg permutations
length = math.factorial(len(str1))
perm = []

while len(perm) < length:
    p = random.sample(res,len(res))
    perm.append(p)


#performing sliding window operation 
i = 4
j = 1

# in this operation a window of size of str1 will be, making a list and then scanning the 
res_final = []
while i<len(res):
    curr_word = res2[j:i]
    for q in curr_word:
        res_final.append(q)
    if res_final in perm:
        print(True)
    else:
        j+=1
        i+=1
        print(curr_word)
    print(False)
print(res_final)'''

#approach 2 
#frequency og each letter

seen = {}
for i in str1:
    seen[i] = seen.get(i,0)+1
w = 0
j = len(str1)

while j<=   len(str2):
    curr_word = str2[w:j]
    seen2 = {}
    for m in curr_word:
        seen2[m] = seen2.get(m,0)+1
    if seen2 == seen :
        print(True)
        break
    j+=1
    w+=1
else:
    print(False)