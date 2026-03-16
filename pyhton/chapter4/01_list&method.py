#lists are mutable
#lst indexing is same as string indexing
#in list any type of data can be stored(string,boolean,int,float)

a = [1, 45, 89.5, "Amit", True, "4567", "Rohan"]
print(a)

#list methods
a.append("Varun")
print(a)
b = [1, 65, 37, 6, 5, 84]
b.sort()
print(b)
b.reverse()
print(b)
a.insert(3,90)
print(a)
c=a.pop(3)
print(c)
print(a)
a.remove("4567")
print(a)