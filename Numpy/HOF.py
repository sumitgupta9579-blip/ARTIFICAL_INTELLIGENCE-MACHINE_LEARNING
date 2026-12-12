import numpy as np

# def add(a,b):
#     return a + b

# def mul(a,b):
#     return a * b

# def call_fun(f,a,b):
#     return f(a,b)
    

# print(call_fun(add,2,3))

# print(call_fun(mul,8,4))

# arr = [12,45,7,89,34]

# largest = arr[0]

# sec_largest = 0

# for num in arr:
#     if num > largest :
#         largest = num

# for num in arr:
#     if num > sec_largest :
#         if num == largest:
#             continue
#         else:
#             sec_largest = num
        


# largest = float('-inf')
# sec_largest = float('-inf')

# for num in arr:
#     if num > largest:
#         sec_largest = largest
#         largest = num

#     elif num > sec_largest:
#         sec_largest = num

# print(largest)
# print(sec_largest)


list =[10,20,10,30,20,40]
arr = []

for num in list:
    if num not in arr:
        arr.append(num)

print(arr)