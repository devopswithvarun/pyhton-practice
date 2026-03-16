#Q=write a program to find largest number among the four.

a1 = int(input("enter number 1:"))
a2 = int(input("enter number 1:"))
a3 = int(input("enter number 1:"))
a4 = int(input("enter number 1:"))

if(a1>a2)and(a1>a3)and(a1>a4):
    print("largest number is:",a1)
elif(a2>a1)and(a2>a3)and(a2>a4):
    print("largest number is:",a2)
elif(a3>a1)and(a3>a2)and(a3>a4):
    print("largest number is:",a3)
elif(a4>a1)and(a4>a2)and(a4>a3):
    print("largest number is:",a4)
    
    print("end of program")
    
#Q= 3 subject ke number lo or unka % nikalo or btao ki vo pass h ya fail, individually tino subject me 33% bhi hone chahiye

marks1= int(input("enter your marks:"))
marks2= int(input("enter your marks:"))
marks3= int(input("enter your marks:"))

total_percentage = (100*(marks1 + marks2 + marks3))/300

if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>33):
    print("you are passed")
else:
    print("you're failed")