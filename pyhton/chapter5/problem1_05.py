#Q= write a program to create a dictionary of hindi words with their values of english words .provide user an option to look it up.

dic={
    "kursi":"chair",
    "seb":"apple",
    "tasvir":"Picture",
    "kela":"banana"
}

word= input("enter the word for seeing its english version:")
print(dic[word])

#Q= write a program to input 8 numbers from the user and display all the unique numbers once.
s=set()
n=input("enter number:")
s.add(int(n))
n=input("enter number:")
s.add(int(n))
n=input("enter number:")
s.add(int(n))
n=input("enter number:")
s.add(int(n))
n=input("enter number:")
s.add(int(n))
n=input("enter number:")
s.add(int(n))
n=input("enter number:")
s.add(int(n))

print(s)