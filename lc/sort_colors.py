"""
we are said to sort the whole array i sorted with bubble sort, 
it would be efficient if we solve using the insertion sort/ selction sort 

so i So I write the code for both Insertion and Selection

                    insertion sort                  selection sort                       

time complexity:  best-o(n)/worstcase-o(n^2)       best-o(n^2)/worstcase-o(n^2)
space complexity:       o(n)                              o(n)                                

1st - insertion.
2nd - selection sort.
3rd - bubble sort.

"""

def bubble_sort(m):
    for i in range(len(m)):
        for j in range(n-i-1):
            if m[j]<m[j+1]:
                m[j],m[j+1] = m[j+1],m[j]
    return m



def insertion_sort(nums):
    n = len(nums)
    for i in range(1,n):
        curr_value = nums.pop(i)
        insert_index = i
        for j in range(i-1,-1,-1):
            if nums[j]>curr_value:
                insert_index = j
        nums.insert(insert_index,curr_value)
    return (nums)
nums = [
    0, 37, 74, 111, 148, 185, 222, 259, 296, 333, 370, 407, 444, 481, 518, 555, 592, 629, 666, 703,
    740, 777, 814, 851, 888, 925, 962, 999, 1036, 1073, 1110, 1147, 1184, 1221, 1258, 1295, 1332, 1369, 1406, 1443,
    1480, 1517, 1554, 1591, 1628, 1665, 1702, 1739, 1776, 1813, 1850, 1887, 1924, 1961, 1998, 35, 72, 109, 146, 183,
]
print(insertion_sort(nums))