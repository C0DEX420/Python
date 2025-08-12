import random

def game():
    print("lets play a game")
    score = random.randint(1, 200)
    # fetch the highscore
    with open("Highscore.txt") as file:
        Highscore = file.read()
    if(Highscore!=""):
        Highscore = int(Highscore)
    else:
        Highscore = 0
    print(f"your score is {score}")    
    if(score>Highscore):
        with open("Highscore.txt", "w") as file:
            file.write(str(score))  
            return score
        
game()            