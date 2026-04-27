n=int(input("Enter n:"))
for i in range(1,n+1):
    for space in range(i,n):
        print("  ",end="\t")
    for j in range(1,i+1):
        if j%2==0:
            print("*",end="\t\t")
        else:
            print("$",end="\t\t")
    print("\n")