"""
we are given an array in which we hve to return the kth mostt frequent elements:

ex:
input : [1,2,3,2,1,2,2,3,2,2,1]
k = 2

we need to return the most frequent elements upto 2

3 : 2 (times)
1 : 3 (times)
2 : 6 (times)

so 1,2 is the answer

"""
nums = [1]
k = 1

res = []
seen = {}
for i in nums:          # creating a dict
    seen[i] = seen.get(i,0)+1
while k > 0:
    maximum = max(seen,key = seen.get)
    res.append(maximum)
    del seen[maximum]
    k-=1
print(res)

# this approach is not the efficient one, 
# learn heap to save time com[lexity]