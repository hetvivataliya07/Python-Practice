n=int(input("Enter n::"))
k=1
for i in range(1,n+1):
    for space in range(i,n):
        print("  ",end="\t")
    for j in range(1,i+1):
        print(k,end="\t\t")
        k=k+1
    print("\n")