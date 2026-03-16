#tuples are immutable
#hamesa circle braces() me hi likhe jate h
#ye string se alag aise h ki isme different datatypes ho skte h lekin string me only string 
a = (1, 2, 3, "Varun", 4.5, False)
print(type(a))
#single valued tuple
b = (1,)
print(type(b))

#tuple methods
c = a.count(2)
print(c)
d = a.index(4.5)
print(d)
a1 = (1,2,3)
repeated_tuple = a1*3
print(repeated_tuple)
b1 = (1,2,3,4)
print(2 in b1)
print(5 in b1)
