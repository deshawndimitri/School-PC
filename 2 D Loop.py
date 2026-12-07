#basic 2D loop
n = int(input("Enter a number:"))  

for i in range(1, n+1):     # 1
    for j in range(1, i+1): # 1 2
        print(j, end = " ") # 1 2 3
    print()
    
for i in range(n, 0, -1): #0 1 2
    for j in range(i):    #0 1
        print(j, end=" ") #0
    print()

for i in range(1, n + 1):     #1
    for j in range(i, 0, -1): #2 1
        print(j, end=" ")     #3 2 1
    print()      