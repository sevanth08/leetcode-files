t = int(input()) 
for i in range(t):
    n = int(input())
    s = input()
    count = 0
    res = []
    for i in s:
        res.append(i)
    if res[0] == 'B':
        count+=1
    for i in range(1,len(res)):
        if res[i] == res[i-1]:
            count+=1
print(count)    