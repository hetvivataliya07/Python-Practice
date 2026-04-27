n=int(input("Enter N::"))
sum=0
temp=n
while n>0:
    n1=n%10
    ans=n1*n1*n1
    sum=sum+ans
    n=n//10
if sum==temp:
    print("Armstrong")
else:
    print("Not Armstrong")