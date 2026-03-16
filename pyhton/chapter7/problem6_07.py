#Q= print a pattern of star usinf for loop
#   *
#  ***
# *****

n=int(input("enter a number:"))

for i in range(1,n+1):
    print(" " * (n-i), end ="")
    print("*" * (2*i-1) , end ="")
    print()
    
# print continue rkhe ki space ke baad star next line me print na ho jaye isliye