def count (s1):
    lower=0
    upper=0
    for i in s1:
        if i.islower():
            lower=lower+1
        else:
            upper=upper+1
    print("Upper case:",upper,"Lower case:",lower)
s1=input("Enter String::")
count(s1)