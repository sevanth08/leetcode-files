"""
we can operate on the (n-1) elements in the arrr and we need to return the number of moves
to make all the elements in the arr equal

input = [1,2,3]
output = 3

[1,2,3] -> [2,3,3] -> [3,4,3] -> [4,4,4]

<<--------REMEMBER EVERY ITERATION 2 ELEMENTS ARE INCREASED BY 1-------------------->>
here it is clear they start with 1st number and they add one to all the numbers seen like tht 

"""
nums = [1,2,3,8,9]
seen = {}
count = 0
smallest = min(nums)
for num in nums:
    count+= num-smallest
print(count)