p1 = "subscribe this channel"
p2 = "Make a lot of money"
p3 = "Buy now"
p4 = "Limited time offer"
p5 = "Click here"

message = input("Enter the message: ")

if((p1 in message) or (p2 in message) or (p3 in message) or (p4 in message ) or (p5 in message)):
    print("this is a spam comment")
else:
    print("Its a Valid Comment")