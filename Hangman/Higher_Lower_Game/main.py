# display the game title
from art import logo,vs
from game_data import data
import random
def format_data(account):  # print it in printable format
    account_name = account["name"]
    account_descr = account["description"]
    account_country = account["country"]
    return f"{account_name}, {account_descr}, from {account_country}"

def calculate_result(user_guess, a_followers, b_followers):
    if a_followers > b_followers:
        if user_guess == "a":
            return True
    else:
        if user_guess == "b":
            return True

game_should_continue = True
current_score = 0
account_b = random.choice(data)
while game_should_continue:
    print(logo)
    # import random , data list from the game_data lib
    # randomly take two dict
    account_a = account_b
    account_b = random.choice(data)

    print(f"Compare A : {format_data(account_a)}")
    print(vs)
    print(f"Against B : {format_data(account_b)}")

    # ask the user to guess who has more followers
    guess = input("Who has more followers? Type 'A' or 'B': ").lower()
    # compare the followers of both the personality
    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]

    # if the user guessed it right then increment the current score else display the final score
    if calculate_result(guess, a_follower_count, b_follower_count):
        current_score += 1
        print(f"You're right, Current Score : {current_score}")
    else:
        print("\n" * 20)
        print(logo)
        print(f"Sorry you guess it Wrong, You Lose, Final Score: {current_score}")
        game_should_continue = False
# if the guess is correct then shift the Guess B to A guess and pick one random guess from the dict data










