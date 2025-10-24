s1=input("enter a set value").split()

frozen=frozenset(s1)

print("frozen set:",frozen)

set1=("flowers","fruits","veg")

print("union with set1:",frozen.union(set1))
print ("intersection with set1:",frozen.intersection(set1))

print("difference with set1:",frozen.difference(set1))
