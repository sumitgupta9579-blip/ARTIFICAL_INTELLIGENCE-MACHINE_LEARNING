list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

common_ele = []

n1 = len(list1)
n2 = len(list2)

i = 0
j = 0

while i < n1 and j < n2:

    if list1[i] == list2[j]:
        common_ele.append(list1[i])
        i += 1
        j += 1

    elif list1[i] < list2[j]:
        i += 1

    else:
        j += 1

print(common_ele)