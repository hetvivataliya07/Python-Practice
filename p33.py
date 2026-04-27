s1=input("Enter s1:")
for i in s1:
    if i.islower():
        s2=s1[i]
    if i.isupper():
        s3=s1[i]
print(s2+s3)