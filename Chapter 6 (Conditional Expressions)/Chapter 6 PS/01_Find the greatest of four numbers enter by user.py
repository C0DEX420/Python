a1 = int(input("Enter the Number 1:"))
a2 = int(input("Enter the Number 2:"))
a3 = int(input("Enter the Number 3:"))
a4 = int(input("Enter the Number 4:"))

if(a1>a2 and a1>a3 and a1>a3 and a1>a4):   # this program can also be done using only IF statements or using IF-ELIF statements
    print("The Greatest No is:", a1)
elif(a2>a1 and a2>a3 and a2>a4):
    print("The Greatest No is:", a2)
elif(a3>a1 and a3>a2 and a3>a4):
    print("The Greatest No is:", a3)
elif(a4>a1 and a4>a2 and a4>a3):
    print("The Greatest No is:", a4)
else:
    print("All Numbers Are Equal Plz Enter a Different Value")
    
