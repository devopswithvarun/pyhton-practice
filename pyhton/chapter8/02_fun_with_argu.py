def ful(name1):
    print("hello" + name1)
ful("varun")


def arg(name2 , end):
    print("good day" + name2)
    print(end)
arg("varun", "thankyou")

def arg2(name3 , end):
    print("good day" + name3)
    print(end)
    return "done"
a = arg2("varun", "thankyou")
print(a)


def  arg3(name4):
    print(f"hello, {name4}")

arg3(name4 = input("enter your name:"))    