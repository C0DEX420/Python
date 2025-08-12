import random
'''
1 = snake
2 = water 
3 = gun
'''


computer = random.choice([-1 , 0 , 1])
youstr = input("Enter Your Choie:")
youdict = {"s": 1 , "w": -1 , "g": 0}
reversedict = { 1: "snake" , -1: "water" , 0: "gun"}
you = youdict[youstr]

# by now we have 2 numbers , variables you and computer

print(f" you choose {reversedict[you]}\ncomputer choose{reversedict[computer]} ")

if(computer == you):
    print("draw match")
else:    

    if(computer == -1  and you == 1):
        print("you win!")

    elif(computer == -1 and you == 0):
        print("you loose!") 

    elif(computer == 1  and you == -1):
        print("you loose!")

    elif(computer == 1 and you == 0 ):
        print("you win!")

    elif(computer == 0 and you == -1):
        print("you win!")

    elif(computer == 0 and you == 1):
        print("you loose!")

    else:
        print("Something Is Wromg")
