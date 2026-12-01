"""
13-11-26 
we are given a string in whcih we have to find the length of the longest substring without repeating characters

input = abcabd
output = 3 ('abc')

"""
s = input(' Enter string!: ')
res = []
final_res = []
count = 0
curr_count = 0
for i in (s):
    res.append(i)
for j in range(len(res)):
    if res[j] not in final_res:
        final_res.append(res[j])
        curr_count = len(final_res)
        if count < curr_count :
            count = curr_count
        count = max(curr_count,count)
    else:
        final_res = final_res[final_res.index(res[j])+1:]
        final_res.append(res[j])
print (count)