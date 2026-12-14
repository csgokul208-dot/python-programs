#Sum of numbers from 1 to n
'''count=0
n=int(input("ENTER A NUMBER "))
for i in range(1,n+1):
    count+=i
print(count)'''

#Sum of even numbers from 1 to n
'''num=int(input("ENTER A NUMBER"))
even=0
for i in range(1,num+1):
    if i%2 == 0:
        even+=i
print(even)'''

#Sum of odd numbers from 1 to n
'''o=int(input("ENTER A NUMBER"))
odd=0
for i in range(1,o+1):
    if i%2 == 1:
        odd+=i
print(odd)'''

#Count even numbers from 1 to n
'''n=int(input("ENTER A NUMBER: "))
even=0
for i in range(1,n+1):
    if i%2 == 0:
        even+=1
print(even)

#Count odd numbers from 1 to n
n=int(input("ENTER A NUMBER"))
odd=0
for i in range(1,n+1):
    if i%2 == 1:
        odd+=1
print(odd)'''

#Sum of squares from 1 to n

'''num=int(input("ENTER A NUMBER"))
sq=num*num*num
print(sq)'''
# square roots tables
'''square=int(input("ENTER A NUMBER"))
sq=0
for i in range(1,square+1):
    sq+=i*i
print(sq)'''
# Sum of multiply by 5:
'''num=int(input("ENTER A NUMBER"))
sum=0
for i in range(5,num+1,5):
    
        sum+=i
print(sum)'''

#count number divisible by 3
'''num=int(input("ENTER A NUMBER"))
count=0
for i in range(1,num+1):
    if i%3 == 0:
        count+=1
print(count)'''
#this is concept for what will happen the input value if we under or below for loop
'''sum=0
for i in range(5):
    num=int(input("ENTER A NUMBER"))
    sum+=num
print(sum)'''
# finding an average
'''n=int(input("ENTER A NUMBER "))
total=0
for i in range(n):
    num=int(input("ENTER A NUMBER"))
    total+=num
average=total // n
print(average)'''

#Count positive numbers
'''num=int(input("ENTER A NUMBER: "))
pos=0
for i in range(num):
    p=int(input("ENTER A NUMBER: "))    
    if p >0:
        pos+=1       
print("NUMBER OF POSITIVE ",pos)'''

#Count negative numbers
'''num=int(input("ENTER A NUMBER: "))
neg=0
for i in range(num):
    n=int(input("ENTER A NUMBER: "))
    if n<0:
        neg+=1
print("NUMBER OF NEGATIVE ",neg)'''

#Count zeros
'''zero=int(input("ENTER A NUMBERS: "))
z=0
for i in range(zero):
    ze=int(input("ENTER A NUMBER: "))
    if ze == 0:
        z+=1
print("NUMBER OF ZEROS",z)'''

'''
#Sum only even input numbers
num=int(input("ENTER A NUMBERS"))
sum=0
for i in range(num):
    nu=int(input("ENTER A NUMBER"))
    if nu %2 ==0 :  
        sum+=nu
print(sum)'''

'''
#Sum only odd input numbers
n_odd=int(input("ENTER A NUMBER"))
nu_odd=0
for i in range(n_odd):
    odd=int(input("ENTER A NUMBER"))
    if odd % 2==1 :
        nu_odd+=odd
print(nu_odd)
'''
#factorial numbers programs
f=int(input("ENTER A NUMBER: "))
factorial=1
for i in range(1,f+1):
    factorial*=i
print(factorial)













   