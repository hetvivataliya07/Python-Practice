n=int(input("Enter n:"))
l1=[]
print("Enter List:")
for i in range(n):
    a=int(input())
    l1.append(a)
print("List1=",l1)
def list (l1):
    l2=[]
    for i in l1:
        if i not in l2:
            l2.append(i)
    return l2
print("List2=",list(l1))