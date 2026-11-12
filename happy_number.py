"""
happy number is a number which in which continious suqaring of 
the number after splitting  gives , exactly 1 at the end

input = 19
output = True
 
"""
n = int(input("enter the numbers: "))
seen = set()
def squire(n):

    if n == 1:
        return True
    if n in seen:
        return False
    seen.add(n)
    sum = 0
    for i in str(n):
        sum += int(i)**2
    return squire(sum) 
print(squire(n))