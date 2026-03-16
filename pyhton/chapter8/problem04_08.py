# WAP to remove and strip a given word from a list

def rem(l, word):
    n=[]
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n

l=["varun", "ankit", "rohit", "anikesh"]
print(rem(l, "an"))