list = [0,5,0,3,8,0,2]

n = len(list)
j = 0

for i in range(n):
    if(list[i] != 0):
        temp = list[i]
        list[i] = list[j]
        list[j] = temp
        j = j+1
            
print(list)