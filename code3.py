import random
option=[1,2,3,4,5,6]
onion=[23,15,17,67,999999]

player=0
window=0
score=0
score2=0

print("welcome to the game, you will have 6 turns to roll the dice. After you finished, you will compared with this mr pro strongest of the strong dice roller.")
answer=input("Do you want play ?")
if answer.lower != "yes":
      quit()

while True:
    user_input=input("do you want to roll your dice ?")
    if user_input == "yes":
            random_number=random.randint(0, 2)
            user_input=option[random_number]
            print(user_input)
            score=score+user_input
    elif user_input =="no":
          print("aw ur point", score)
          print("computer point", score2)
          if score > score2:
                print("you won")
          elif score < score2:
                print("ez ez")  
          break
        
    random_score=random.randint(2, 10)
    computer_input=onion[random_number]
    print("computer rolled", computer_input)
    
        