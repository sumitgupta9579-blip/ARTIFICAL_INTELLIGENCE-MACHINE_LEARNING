arr1 = [1,4,7,9]

arr2 = [2,3,8,10,11,12,15,20]

ans = []

i = 0
n1 = arr1.__len__()
j = 0
n2 = arr2.__len__()

while(i < n1 and j < n2 ):
    if(arr1[i] < arr2[j]):
        ans.append(arr1[i])
        i = i+1
    else:
        ans.append(arr2[j])
        j = j+1


while(i<n1):
    ans.append(arr1[i])
    i = i+1


while(j<n2):
    ans.append(arr2[j])
    j = j+1

print(ans)

