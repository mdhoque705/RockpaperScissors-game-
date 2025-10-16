#  Rock paper scissors game
import random

def get_choice():
    players_choice = input("Enter rock, paper or scissors: ").lower()
    Choice_list = ["rock", "paper", "scissors"]
    computer_choice = random.choice(Choice_list)
    choice = {"player": players_choice, "Computer": computer_choice}
    return choice

def check_win(player, computer):
    print(f"You Chose {player} and The Computer Chose {computer} ")
    if player == computer:
        return"It's a tie!"
    elif player=="rock": 
      if computer=="paper":
       return "Paper Covers Rock! You lose."
      else:
         return"Rock smashes Scissors! You Win!" 
    elif player=="paper": 
      if computer=="rock":
       return "Paper Covers Rock! You Win!."
      else:
         return"Scissors Cut Papers! You Lose." 
    elif player=="scissors": 
      if computer=="paper":
       return "Scissors Cut Papers! You Win!."
      else:
         return"Rocks break Scissors! You Lose."
    else:
       return "Invalid Input!"

    
choices=get_choice()
result= check_win(choices["player"], choices["Computer"])
print (result)






