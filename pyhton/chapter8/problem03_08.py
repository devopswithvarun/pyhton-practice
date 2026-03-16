#print lro star pattern ko usinf function and recurssion


def pattern(n):
    if (n == 0 ):
        return 
    print("*" * n)
    pattern(n-1)
    
n = int(input("enter a number:"))
# print(f"the pattern for this value is: {pattern(n)}")
pattern(n)