def odd_even(n):
    if (n % 2 == 0):
        return "EVEN"
    else:
        return "ODD"
n=int(input("Enter n: "))
print(odd_even(n))