#Q= print a pattern of star usinf for loop
# ***
# * *
# ***

n = int(input("enter a number:"))

for i in range(1,n+1):
    if(i == 1 or i == n):
        print("*"*n , end="")
    else:
        print("*" , end="")
        print(" "*(n-2) , end="")
        print("*", end="")    
    print("")
    
    
    
# print kro table ko reverses order me

n = int(input("enter a number:"))

for i in range(1,11):
    print(f"{n} X {11-i} = {n*(11-i)} ")