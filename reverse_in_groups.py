# Input: arr[] = [1, 2, 3, 4, 5, 6, 7, 8], k = 3 
# Output: [3, 2, 1, 6, 5, 4, 8, 7]

# arr = [1, 2, 3, 4, 5, 6, 7, 8] 
# k = 3

# first=arr[0:3]
# second=arr[3:6]

# third=arr[6:8]

# new=[]
# new.append(first[::-1])
# new.append(second[::-1])
# new.append(third[::-1])


# new_list=[]
# for i in new:
#     for j in i:
#         new_list.append(j)
# print(new_list)

arr = [1, 2, 3, 4, 5, 6, 7, 8] 
k = 3

for i in range(len(arr)):
    n=2
    if arr[i]<k+1:
        print(arr[i])
    elif arr[i]>n and arr[i]<k*n+1:
        print(arr[i])
    elif arr[i]>k*n+1 and arr[i]<k*n+1:
        print(arr[i])
    n+=1
    