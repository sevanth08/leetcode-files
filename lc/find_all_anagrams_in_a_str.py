"""
we are given a string s and p 
we need to return the startng indices of p's anagrams in s.

input:
p = ab
s = cbeeabkba

output:
[4,7] ab and ba

"""
p = input('enter P: ')
s = input('enter S: ')

# im calculating   
i = 0
j = len(p)

# inisiating values
res = []
seen2 = {}
seen1 = {}


#seen1 for p
for m in p:
    seen1[m] = seen1.get(m,0)+1
for ch in s[:j]:
    seen2[ch] = seen2.get(ch,0)+1
if seen1 == seen2:
    res.append(i)
#operation of adding and removning element:
while j< len(s):
    #out
    seen2[s[i]] -= 1
    if seen2[s[i]] == 0:
        del seen2[s[i]]
    #in    
    seen2[s[j]] = seen2.get(s[j],0)+1
    i+=1
    j+=1
    if seen1 == seen2:
        res.append(i)

print(res)