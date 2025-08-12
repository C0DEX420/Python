marks = int(input("enter the marks:")) #if,elif,else statements are multiway decition making statements due to certain conitions in our code

if (marks<=35):
    print("you are fail")
elif (marks>35 and marks<60):
    print("you are pass")
elif (marks>=60 and marks<90):
    print("you are pass with distinction")
else:
    print("invalid marks")      
