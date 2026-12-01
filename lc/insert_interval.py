"""
we are given a int:list[list]  we need to insert the given list2 if they overlapp

for ex:

input:  [[1,3],[6,9]] 
list2 = [2,5]

output: [[1,5],[6,9]]

"""

intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]]
intersect = [4,8]

n = len(intervals)

# inserting the value in correct position
for i in range(len(intervals)):
    if intersect[0]<=intervals[i][0]:
        intervals.insert(i,intersect)

# if the intervals list is empty and also have given newList 
if len(intervals) == n:
    intervals.append(intersect)

# merging better to know Leetcode no.56 for better understanding
fin_res = []
for interval in intervals:


    #checking if element in second position of current element is min only,  
    if not fin_res or fin_res[-1][1] < interval[0]:
        fin_res.append(interval)


    # if second position element is maximum than next first position, implement below written code
    else:
        fin_res[-1] = [fin_res[-1][0],max(fin_res[-1][1],interval[1])]
        #simmple logic fixes everythingwe are making sure tht max(range is selected)

print(fin_res)

