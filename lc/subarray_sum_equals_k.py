"""
we are given a target element need to find out how many elements needed to make equals k 

input:
[2,3,5,6]
k = 8

output = 2

"""
nums = [-1,-1,1]
k = 0

#logic part
right  = 0
left  = 0
count = 0
curr_sum = 0
seen ={0:1}
for num in nums:
    curr_sum+=num
    count+=seen.get(curr_sum-k,0)
    seen[curr_sum] = seen.get(curr_sum,0)+1
print(count)