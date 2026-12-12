arr = [1, 2, 3, 5, 6]
n = 6
sum = 0
for i in range(n+1):
    sum = sum + i
print(sum)
final_sum = 0
for i in arr:
    final_sum = final_sum + i

print("Missing Number is : ", sum - final_sum )
