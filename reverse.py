# Input: arr[] = [1, 4, 3, 2, 6, 5] 
# Output:  [5, 6, 2, 3, 4, 1]

arr = [1, 4, 3, 2, 6, 5]
new_arr=[]
for i in range(len(arr)):
    a=arr.pop()
    new_arr.append(a)
print(new_arr)


