# str = "aabbcddee"

# freq_1 = {}
# for char in str:
#     if char not in freq_1:
#         freq_1[char] = 1
#     else :
#         freq_1[char] += 1

# print(freq_1)

# for char in freq_1:
#     if(freq_1[char]==1):
#         print(char)
#         break



def first_unique(text):
    frequency = {}

    for char in text:
        frequency[char] = frequency.get(char , 0) + 1

    for char in text:
        if frequency[char] == 1 :
            return char

    return -1 

print(first_unique("aabbcddee"))
print(first_unique("aabb"))
    
