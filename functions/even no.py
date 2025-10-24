def print_even(*num):
    print("Even numbers are:")
    for n in num:
        if n%2==0:
            print(n)

print_even(2,3,4,5,6,7,8)
