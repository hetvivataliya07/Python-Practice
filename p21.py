def max3 (a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c
a=int(input("Enter a:"))
b=int(input("Enter b:"))
c=int(input("Enter c:"))
max=max3(a,b,c)
print("Maximum=",max)