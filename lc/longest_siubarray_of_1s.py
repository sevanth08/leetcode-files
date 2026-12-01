"""
we are given a list of 0's and 1's we need to return the longest possbile length of the 1's after removing 0

input:
[1,0,0,1,1,1,0,1,1,0,0,1]

output:
5
"""
nums = [1,1,0,0,1,1,1,0,1]
res = []

for i,val in enumerate(nums):
    if val == 0:
        res.append(i)
fin_count = 0
if len(res) == 0:
    print(len(nums))
else:
    count = max((res[1]-1),(len(nums)-res[-2]-2))
    fin_count = count

    # this is for the consecutive numbers
    for i in range(1,len(res)-1):
        count = ((res[i+1]-res[i-1])-2)
        if count > fin_count:
            fin_count = (count,fin_count)
    print(fin_count)
