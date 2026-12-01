"""
we are given an array in which we need to rotate an array and return the index of tht search element

input = [5,6,7,1,2,3,4]
target = 7

output = 2

returning the index of the search element

"""

nums = [5,6,7,1,2,3,4]
target = 2
right = len(nums)-1
left = 0
while left<right:
    mid = (left+right)//2
    if nums[mid]>nums[right]:
        left = mid+1
    else:
        right = mid
min_index =  left
n = len(nums)
if min_index == 0:
    l,r = 0, n - 1
elif target>=nums[0] and target<=nums[min_index-1]:
    l,r = 0,min_index-1
else:
    l,r = min_index,n-1
found = False
while l<=r:
    m = (l+r)//2
    if nums[m]==target:
        ans = m
        found = True
        break
    elif nums[m] < target:
        l = m + 1
    else:
        r = m - 1
if found:
    print(ans)
else:
    print(-1)