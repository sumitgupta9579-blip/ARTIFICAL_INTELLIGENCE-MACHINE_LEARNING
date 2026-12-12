color = ['red', 'green', 'blue', 'yellow']
t_shirt = ['small', 'medium', 'large']

# Method - 1 
# pair1 = []
# for n1 in color:
#     for n2 in t_shirt:
#         pair1.append((n1,n2))

# Method - 2
# pair = [ (n1,n2) for n1 in color for n2 in t_shirt ]

# print(pair1)

# number1 = [ 1,2,3]
# number2 = [10,20]

# for n1 in number1:
#     for n2 in number2:
#         if(n1 + n2 > 12):
#             pair1.append((n1,n2))

# pair = [ (n1,n2) for n1 in number1 for n2 in number2 if n1 + n2 > 12 ]

# print(pair)

# num1 = [ 1,2,3,4,5]
# num2 = [1,2,3,4,5]

# ans  = [(n1,n2) for n1 in num1 for n2 in num2 if  n1 != n2 and (n1*n2)%2==0]

# print(ans)

marks = [
    [75,80,90],
    [60,65,70],
    [95,88,92]
]

# Flatten a number 

# flat = [ e for r in marks for e in r ]

# only number > 75 

# flat = [ e for r in marks for e in r if e > 75 ]

#  Increase number by 5 

# flat = [  e + 5 for r in marks for e in r]

# print(flat)

numbers = [ 
    [10,-5,20],
    [-3,15,-8],
    [25,0,12]
]

# ans = [e if e >=0 else 0 for r in numbers for e in r ]
# print( ans)

digit = [ 1 , 2 , 3]

# ans = [(n1,n2,n3) for n1 in digit for n2 in digit for n3 in digit]

ans = [(n1,n2,n3) for n1 in digit for n2 in digit for n3 in digit if n1!=n2 and n2!=n3 and n1!=n3]

# print(ans)

words = ["education" , "python" , "analytics"]

vowels = [e for r in words for e in r if e == 'a' or e == 'e' or e == 'i' or e == 'o' or e == 'u' ]
# print(vowels)


cart = [
    [100,250,50],
    [500,200],
    [120,80,300,100]
]

 
total = [ sum(c) for c in cart]
# print(total)

prices = [ 500,1200,2500,800,1500]

tax = [r*1.18 if r > 1000 else r*1.05 for r in prices]
print(tax)



