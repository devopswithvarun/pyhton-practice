s = {}
print(type(s))
s = {1,2,34,55,65}
print(type(s))
e = set()
print(type(e))

#Operations
s.add(566)
print(s)
print(len(s))
s.remove(55)
print(s)
s.pop()
print(s)
s.clear()
print(s)

s1={1,2,3,24,56}
s2 = {1,4,34,24}
print(s1.union(s2))
print(s1.intersection(s2))


a.join(["i","love","pyhton"])