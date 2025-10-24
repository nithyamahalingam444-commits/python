l1=input("enter a value").split()
l2=input("enter a name").split()

set1=set(l1)
set2=set(l2)

if set1 & set2:
    print("the list have at least one in common")
else:
    print("the list have no common elements")

    
