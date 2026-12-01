"""
need to return the position of the fiest occourance of the element and the last occourance of the element.

input:
[1,2,3,5,5]

output:
[3,4]

"""
nums = [5,3,2,6,2]
target = 2
i = 0
res = []
while i<len(nums):
    if nums[i] == target:
        res.append(i)    
    i+=1
if -1 not in res:
    print(res)
else:
    print([-1,-1])