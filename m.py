'''n=int(input("ENTER A NUMBER : "))
for i in range(n):
    for j in range(n):
        if i==0 or i == n-1 or j == 0 or j == n-1:
            print("*",end = " ")
        else:
            print(" ", end= " ")
    print()


n = int(input("ENTER A NUMBER : "))
for i in range(n):
    for j in range(i +1 ):
        if j == 0 or j == n-1 or j == i or i == n-1:
            print("*",end=" ")
        else:
            print(" ", end= " ")
    print()

n = int(input("ENTER A NUMBER: "))
for i in range(n):
    for k in range(n-i-1):
        print(" ",end=" ")
    for j in range(2*i+1):
        if i==n-1 or j==0 or j==2*i:
                print("*",end=" ")
        else:   
            print(" ",end=" ")
    print()'''


n=int(input("ENTER A NUMBER : "))
for i in range(n):
    for k in range(i):
        print(" ",end="")
    for j in range(n-i):
        if i == 0 or j == 0 or j == n-i-1:
            print("*", end=" ")
        else:
            print(" ",end=" ")
    print()