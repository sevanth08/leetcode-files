seen ={}
nums = [1,2,3,4,5,6,7,8,9,0]
input_num = input("enter the numbers")
for i in input_num:
    seen[i] = seen.get(i,0)+1
for key, value in seen.items():
    print(key,"repeated",value, "times bitch!!")