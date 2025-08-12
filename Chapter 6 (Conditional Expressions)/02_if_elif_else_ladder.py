a = int(input("enter your loan amount: "))

b = int(input("enter your salary: "))
c = int(input("enter your credit score"))
# PYTHON/Chapter 6 (Conditional Expressions)/02_if_elif_else_ladder.py          

if(a>2000000):
    if(b>60000):
        if(c>800):
            print("congrulations! you are eligible for the loan")
        elif(c<600):
            print("sorry  are not eligible for the loan terms and conditions apply")
        elif(a<1000000):
            print("sorry  are not eligible for the loan terms and conditions apply") 
    elif(b<45000):
        print("sorry are not eligible for the loan terms and conditions apply")
    
else:
    print("sorry  Sir Please Try In Another Bank")