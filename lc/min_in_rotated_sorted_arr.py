"""
greg said i need to seah in roated arrya dn tht too min, and then here i have an idea

i fin the max element index and then i'll add the +1 to tht index here we go we get tht answer

input = [3,4,5,1,2]
output = 3

"""

nums = [3,4,5,1,2]
right = len(nums)-1
left = 0
while left<right:
    mid = (left+right)//2
    if nums[mid]>nums[right]:
        left = mid+1
    else:
        right = mid
print(nums[mid])