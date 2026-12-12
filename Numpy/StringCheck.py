# # s = "Sumit"
# s = "DaD"
# rev_s = s[::-1]
# if(s==rev_s):
#     print("Yes ! ")
# else:
#     print("No ! ")
# # print(rev_s)

def is_Palindrome(text):
    cleaned = ""

    for char in text.lower():
        if char.isalnum():
            cleaned += char 

    left = 0
    right = len(cleaned)-1

    while left < right:
        if(cleaned[left] != cleaned[right]):
            return False

        left += 1
        right -= 1
    return True

print(is_Palindrome("A man , a plan , a canal : Panama"))
print(is_Palindrome("RaceCar"))