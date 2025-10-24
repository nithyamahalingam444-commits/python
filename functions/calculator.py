def cal(a,b, operation):
    if oper=="add":
        print("addition:", a=b)
    elif oper=="sub":
        print("subtraction:", a-b)
    elif oper=="mu":
        print("multiplication:",a*b)
    elif oper=="div":
        print("division:",a/b)
    else:
        print("invalid operation")

cal(10,4, add)
