n=input("Enter string:")
m=""
i=0
for i in n:
    m=i+m
if n==m:
    print("Palendrom")
else:
    print("Not Palendrom")