names=[]
while True:
    name=input("enter name(or 'stop' to finish):")
    if name.lower()=='stop':
        break
    names.append(name)

print("\nNames entered:")
for n in names:
    print(n)
