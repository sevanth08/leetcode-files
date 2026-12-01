res = []
n = int(input())
for i in range((t)):
    a,b,c = map(int,input().split())
    res = [a,b,c]
    res.sort()
    if res[0]+1 == res[1] and res[1]+1 == res[2]:
        print("Yes")
    else:
        print('No')
