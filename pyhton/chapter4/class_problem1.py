#exp4(i):use of list in python 

n = int(input("enter number of students in class:"))
list=[]

for i in range(n):
    student = input("name of student:")
    list.append(student)
    


presence = input("name of the student you wanna check, is present in class:")

if presence in list:
    print("student is present in list/class")
else:
    print("student is not present in class") 