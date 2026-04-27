a=int(input("Enter a: "))
b=int(input("Enter b: "))
ch=input("Enter sign: ")
if ch == '+':
    ans = lambda a,b : a+b
    print ("Addition: " ,ans(a,b))
elif ch == '-':
    ans = lambda a,b : a-b
    print("Subtraction: " , ans(a,b))
elif ch == '*':
    ans = lambda a,b : a*b
    print("Multiplication: " , ans(a,b))
elif ch == '/':
    ans = lambda a,b : a/b
    print("Divition: " , ans(a,b))
elif ch == '%':
    ans = lambda a,b : a%b
    print("Modulo: " , ans(a,b))