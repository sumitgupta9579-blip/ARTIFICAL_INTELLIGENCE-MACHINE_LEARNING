list = [10,20,30,40,50]

new_list = []

n = len(list)

sum = 0

for i in range(n):
    sum = sum + list[i]

avg = sum / n 

print(avg)

for i in range(n):
    if(list[i] > avg):
        new_list.append(list[i])

print(new_list)