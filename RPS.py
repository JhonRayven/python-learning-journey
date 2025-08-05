import random


def get_choices():
    Player_Choice = input("Enter a choice (rock,paper,scissors):")
    options = ["rock", "paper", "scissors"]
    Computer_Choice = random.choice(options)
    choices = {"Player": Player_Choice, "Computer": Computer_Choice}
    return choices


print(get_choices)


def check_win(player, computer):
    print(f"you chose: {player} computer chose: {computer}")
    if player == computer:
        return "it's a tie"

    elif player == "rock":
        if computer == "scissors":
            return "Rock beats scissors, You win!"
        else:
            return "Paper beats rock, You lose!"

    elif player == "paper":
        if computer == "rock":
            return "Paper beats rock, You win!"
        else:
            return "Scissors beats paper, you lose!"

    elif player == "scisssors":
        if computer == "paper":
            return "Scissors beats paper, You win!"
        else:
            return "Rock beats scissors, you lose!"


Choices = get_choices()
result = check_win(Choices["Player"], Choices["Computer"])
print(result)
