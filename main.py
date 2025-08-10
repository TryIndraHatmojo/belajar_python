import random


def get_choices():
    player_choice = input("Enter a choice (rock, paper, scissors)")
    options = ["rock", "paper", "scissor"]
    computer_choices = random.choice(options)
    choices = {"player": player_choice, "computer": computer_choices}
    return choices


def check_win(player, computer):
    print(f"You chose {player}, computer chose {computer}")
    if player == computer:
        return "its draw"
    elif (player == "rock" and computer == "scissor" or player == "paper"
          and computer == "rock"
          or player == "scissor" and computer == "paper"):
        return "you win"
    return "you lose"


choices = get_choices()

print(check_win(choices["player"], choices["computer"]))

