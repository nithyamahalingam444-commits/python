def count_chars(a):

    vowels =0
    consonants=0
    special=0
    for n in a:
        if n.lower() in 'aeiou':
            vowels+=1
        elif n.isalpha():
            consonants+=1
        else:
            special+=1
    print("vowels:",vowels)
    print("consonants:", consonants)
    print("special characters:", special)

count_chars("hi! how are you?")
