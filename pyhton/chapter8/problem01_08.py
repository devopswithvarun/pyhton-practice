#use functions to find greatest number amont three 

a = int(input("enter a number:"))
b = int(input("enter a number:"))
c = int(input("enter a number:"))

def gn():
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c
    
print(gn())