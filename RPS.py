import random  # Import the random module for computer's choice

# s  # This line seems unnecessary, can be removed

def get_choices():
    # Ask the player to enter their choice
    Player_Choice = input("Enter a choice (rock,paper,scissors):")
    # List of possible options
    options = ["rock", "paper", "scissors"]
    # Randomly select computer's choice
    Computer_Choice = random.choice(options)
    # Store choices in a dictionary
    choices = {"Player": Player_Choice, "Computer": Computer_Choice}
    return choices  # Return the choices


# print(get_choices)  # This line prints the function object, not the result. Can be removed or fixed.


def check_win(player, computer):
    # Display what the player and computer chose
    print(f"you chose: {player} computer chose: {computer}")
    if player == computer:
        return "it's a tie"  # Both chose the same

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

    elif player == "scissors":  
        if computer == "paper":
            return "Scissors beats paper, You win!"
        else:
            return "Rock beats scissors, you lose!"


# Get the choices from player and computer
Choices = get_choices()
# Determine the result based on choices
result = check_win(Choices["Player"], Choices["Computer"])
# Print the result
print(result)