def even_number(*num):
    for n in num:
        i=sum(d for d in range(1,n)if n%1==0)
        if i==n:
            print(n, "is a perfect number")
        else:
            print(n,"is not a perfect number")

even_number(3,4,8,5,9,10)
