'''seen ={}
nums = [1,2,3,4,5,6,7,8,9,0]
input_num = input("enter the numbers")
for i in input_num:
    seen[i] = seen.get(i,0)+1
for key, value in seen.items():
    print(key,"repeated",value, "times bitch!!")'''




str ='kjdwdjndn'
res =[]
for i in str:
    res.append(i)
i = 0
j = 0
fin_res = []
j = i
count = 0
curr_count = 0
while j< len(res):
    if res[j] not in fin_res:
        fin_res.append(res[j])
        count+=1
        j+=1
    if count>curr_count:
        count = curr_count
    count = 0
    i+=1
print(count)