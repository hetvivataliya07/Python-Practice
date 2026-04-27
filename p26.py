n=int(input("Enter n:"))
ch=65
k=1
for i in range(1,n+1):
    for space in range(i,n):
        print("  ",end="\t")
    for j in range(1,i+1):
        if(i%2==0):
            print(k,end="\t\t")
            k=k+1
        else:
            print(chr(ch),end="\t\t")
            ch=ch+1
    print("\n")