s1=input("Enter s1:")
s2=input("Enter s2:")
s3=""
len1=len(s1)
len2=len(s2)
if len1<len2:
    n=len1
else:
    n=len2
s2=s2[::-1]
for i in range(n):
    if i<len1:
        s3+=s1[i]
    if i<len2:
        s3+=s2[i]
print(s3)