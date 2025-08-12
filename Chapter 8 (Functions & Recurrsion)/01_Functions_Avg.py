def avg():  #  functions is a group of statements performing a specific task (def fun is for function defination)
    a = int(input("Enter Your Marks:"))
    b = int(input("Enter Your Marks:"))
    c = int(input("Enter Your Marks:"))
    average = (a + b + c)/3
    print(average)
    return "done"
# This is Calling  Function
a = avg()
print("thankyou")