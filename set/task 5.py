a=input("enter a value").split()
b=input("enter a name").split()
c=input("enter a value").split()

set1=set(a)
set2=set(b)
set3=set(c)

common=set1&set2&set3

print("the element is", common)
