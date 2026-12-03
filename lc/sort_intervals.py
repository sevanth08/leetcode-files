"""
sorting methods

1. Bubble sort
2. insertion sort
3. selection sort

"""
nums = [-74,48,-20,2,10,-84,-5,-9,11,-24,-91,2,-71,64,63,80,28,-30,-58,-11,-44,-87,-22,54,-74,-10,-55,-28,-46,29,10,50,-72,34,26,25,8,51,13,30,35,-8,50,65,-6,16,-2,21,-78,35,-13,14,23,-3,26,-90,86,25,-56,91,-13,92,-25,37,57,-20,-69,98,95,45,47,29,86,-28,73,-44,-46,65,-84,-96,-24,-12,72,-68,93,57,92,52,-45,-2,85,-63,56,55,12,-85,77,-39]

'''#1 bubble sort.
for i in range(len(nums)):
    for j in range(i,len(nums)-1):
        if nums[j]<nums[j+1]: 
            nums[j+1],nums[j] = nums[j],nums[j+1]
print(nums)
'''
'''
#2 insertion sort

left = 0
while  left < len(nums):
    min = left
    right = left + 1
    while right < len(nums):
        if nums[right]<nums[min]:
            min = right
        right +=1
    nums[min],nums[left] = nums[left],nums[min]
    left += 1
print(nums)
'''
#3 quick sort

'''def partition(nums, left, right):
    pivot = nums[right]
    i = left - 1
    for j in range(left, right):
        if nums[j] <= pivot:
            i += 1
            nums[i], nums[j] = nums[j], nums[i]
    nums[i+1], nums[right] = nums[right], nums[i+1]
    return i + 1
def quick_sort(nums, left, right):
    if left < right:
        p = partition(nums, left, right)
        quick_sort(nums, left, p - 1)
        quick_sort(nums, p + 1, right)
quick_sort(nums, 0, len(nums)-1)
print(nums)
'''
 
def swap(nums,low,high):
    n = len(nums)
    pivot = nums[high]
    left = low
    right = high-1
    while left<=right:
        while left<=right and nums[left] < pivot:
            left+=1
        while left<=right and nums[right]>pivot:
            right-=1
        if left<right:                    
            nums[left],nums[right] = nums[right],nums[left]
    nums[left],nums[high] = nums[high],nums[left]
    return left
def quick_sort(nums,left,right):
        if left<right:
            p = swap(nums,left,right)
            quick_sort(nums,left,p-1)
            quick_sort(nums,p+1,right)
quick_sort(nums,0,len(nums)-1)
print(nums)

            




"""
def swap(nums,left,right):
            random_index = random.randint(left, right)
            nums[random_index], nums[right] = nums[right], nums[random_index]
            pivot = nums[right]
            i = left - 1
            for j in range(left, right):
                if nums[j] <= pivot:
                    i += 1
                    nums[i], nums[j] = nums[j], nums[i]
            nums[i+1], nums[right] = nums[right], nums[i+1]
            return i + 1
        def sort(nums,left,right):
            if left < right:
                p = swap(nums,left,right)
                sort(nums,left,p-1)
                sort(nums,p+1,right)
        sort(nums,0,len(nums)-1)
        return nums

        
        
        fuh!    leetcode 
        """




import random

class Solution(object):
    def sortArray(self, nums):

        def quick_sort(left, right):

            while left < right:

                pivot_index = random.randint(left, right)
                pivot = nums[pivot_index]

                lt = left
                i = left
                gt = right

                while i <= gt:

                    if nums[i] < pivot:
                        nums[lt], nums[i] = nums[i], nums[lt]
                        lt += 1
                        i += 1

                    elif nums[i] > pivot:
                        nums[i], nums[gt] = nums[gt], nums[i]
                        gt -= 1

                    else:
                        i += 1

                if lt - left < right - gt:
                    quick_sort(left, lt - 1)
                    left = gt + 1

                else:
                    quick_sort(gt + 1, right)
                    right = lt - 1

        quick_sort(0, len(nums) - 1)
        return nums