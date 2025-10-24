def remove_last_key(**data):
    print("original dictionary:", data)
    if data:
        data.popitem()
        print("After removing last key:",data)
    else:
        print("dictionary is empty")

remove_last_key(a=1, b=2, c=3, d=4)
