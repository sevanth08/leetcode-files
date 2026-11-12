"""
we need to make sure tht , we count the number of occourances in the elements in the quesries 
and then counting them and return ing a count list of the elements

for example:
input:

string_List = ['ab','abc','ab']
queries = ['ab','abc','bc']

output = [2,1,0]

"""

str_list = ['abc','ab','ab']
queries  = ['ab','abc','bc']

res = []
count = 0
for i in queries:
    for i  in range(len(queries)):
        if queries[i] in str_list:
            count+=1

    
    res.append(count)
print(res)