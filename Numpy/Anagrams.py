s1 = "Listen"
s2 = "Slient"

freq_1 = {}
for char in s1:
    if char not in freq_1:
        freq_1[char] = 1
    else :
        freq_1[char] += 1

print(freq_1)

freq_2 = {}
for char in s2:
    if char not in freq_2:
        freq_2[char] = 1
    else :
        freq_2[char] += 1

print(freq_2)

if(freq_1[char] == freq_2[char]):
    print("String are Anagrams ")
else:
    print("String are not Anagrams ")