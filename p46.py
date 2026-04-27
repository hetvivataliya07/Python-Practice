# ex1:
l1=[ i for i in range (1,11) ]
print(l1)
print("--------------------------------")

#ex2:
sum=0
l1= [ sum := sum + i for i in range (1,6)]
print("Addition of 1 to 5 in list is: ",l1)
print("--------------------------------")

#ex3:
l1=[ i for  i in range (1,11) if i % 2 == 0 ]
print ("Even numbers from 1 to 10 is: ",l1)
print("--------------------------------")

#ex4:
n= int(input("Enter n: "))
l1=[]
for i in range(n):
    a=int(input())
    l1.append(a)
l2=[ i for i in l1 if i>5 ]
print("Numbers greater than 5 are: ",l2)