#Q= create an empty dictionary and then add your 4 friends name withs their language prefernces.

d={}
print(type(d))

name=input("enter your name:")
lang=input("enter youe language prefrence:")
d.update({name:lang})
name=input("enter your name:")
lang=input("enter youe language prefrence:")
d.update({name:lang})
name=input("enter your name:")
lang=input("enter youe language prefrence:")
d.update({name:lang})
name=input("enter your name:")
lang=input("enter youe language prefrence:")
d.update({name:lang})

print(d)