n= int(input("Enter n::"))
for i in range(1,n+1):
    for space in range(1,i):
        print(" ",end="\t")
    for j in range(0,n-i):
        print("*",end="\t\t")
    print("\n")