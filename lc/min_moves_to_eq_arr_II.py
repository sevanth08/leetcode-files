"""
given an arr of elements we need to return the min number of operations done (adding one element and deleting onne element)
and then providing the min count of the operations performed to mkae all the elements in the arr equal

input = [1,2,3,4]
output = 4

->[1,2,3,4]  ->[2,2,3,4] ->[2,2,2,4] ->[2,2,2,3] ->[2,2,2,2]

->[1,2,9,10] ->[9,2,9,10] ->[9,9,9,10] ->[9,9,9,9]

"""

nums = [1,2,3,4,5]
count = 0
nums.sort()
if len(nums)%2 ==1:
    mid = nums[int(len(nums)/2)]
else:
    mid = nums[int(len(nums)/2)-1]
for i in nums:
    if i>mid:
        count+=(i-mid)
    elif i == mid:
        count+=0
    else:
        count+=(mid-i)

print(count)
print(mid)
print(nums)