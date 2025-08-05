import random
while True:
    print("Welcome to the numebr guessing game!")
    print("You have to guess a number between 1 and 10")
    print("You will get a 5 points for each correct guess and your score will be deducted by 2 points if you guess wrong")

    player_score = 0
    player_answer = input("Enter a number between 1 and 10:")
    random_number = random.randint(1, 10)

    if (player_answer == random_number):
        print("You guessed the number!")
        player_score += 5
    else:
        print(
            f"Wrong guess! the number was {random_number} and your score is {player_score}")
        print("the random number was", random_number)
        player_score -= 2

    play_again = input("Do you want to play again> (yes/no):")
    if play_again == "yes":
        continue
    else:
        print("Thanks for playing!")
        break
print(f"Your final score is {player_score}")
