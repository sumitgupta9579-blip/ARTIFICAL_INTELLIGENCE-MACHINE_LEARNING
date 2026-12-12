# arr = [2,7,11,13]
# target = 9 
# n = len(arr)

# for i in range(n-1):
#     for j in (1,n-1):
#         if(arr[i] + arr[j] == target):
#             print(i,j)
       

def two_sum(arr, target):
    seen = {}

    for i , num in enumerate(arr):
        required = target - num 

        if required  in seen :
            return [seen[required] , i]

        seen[num] = i

    return[]

arr = [2,7,11,15]
print(two_sum(arr, 9))