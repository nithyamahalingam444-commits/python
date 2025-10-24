b=input("enter a name").split()

m=set(b)

print("the set is", m)

remove_item=input("enter item to remove")

if remove_item in m:
    m.remove(remove_item)
    print("number is there removed")
else:
    print("number is not there not removed")

print("the set is",m)
