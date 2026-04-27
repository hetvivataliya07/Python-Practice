n=int (input("Enter n::"))
ch=65
for i in range(1,n+1):
    for space in range(i,n):
        print("  ",end="\t")
    for j in range(1,i+1):
        print(chr(ch),end="\t\t")
        ch=ch+1
    print("\n")