"""
closest sum to the target (triplets)

ex:
wea re given a triplets where we have to find the triplest in which we need to find the,closest possible sum 

Using sorting & two pointers inside a for loop

"""

nums =  [-1,2,1,-4]
target  = 1

n = len(nums)
closest_sum = float('inf')      #initialising infinity we coz curr_sum we don't know how much it will 
                                #be so infinity in the 25th this actually break and it should in order to maintaina lowest possibl closest sum

nums.sort()                 #sorting is important here
for i in range(n):
    if i>0 and nums[i] == nums[i-1]:
        continue
    left, right = i+1 , n-1
 
    while left<right:               #two ponters to check in intrvals
        curr_sum = nums[i]+nums[left]+nums[right]    
        if abs(curr_sum-target) < abs(closest_sum - target):
            closest_sum = curr_sum
        if curr_sum == target:          # closest is always the sum tht is eq to target 
            break
        if curr_sum<target:
            left+=1
        else:
            right-=1

print(closest_sum)              # closest sum 
