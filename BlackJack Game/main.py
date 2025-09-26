import random
import art

def blackjack():
    def deal_card():
        """Returns a random card from the deck."""
        cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
        return random.choice(cards)

    def calculate_sum(cards):
        """Calculates the total sum of the cards, handling the Ace correctly."""
        total = sum(cards)
        if total == 21 and len(cards) == 2:
            return 0  # Blackjack!
        while total > 21 and 11 in cards:
            cards.remove(11)
            cards.append(1)
            total = sum(cards)
        return total

    while True:  # Loop to allow replaying the game
        user_cards = []
        computer_cards = []
        
        choice = input("\nDo you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
        if choice != "y":
            print("Thanks for playing! Goodbye!")
            break  # Exit the game loop
        
        print("\n" * 20)
        print(art.logo)
        
        # Dealing initial cards
        for _ in range(2):
            user_cards.append(deal_card())
            computer_cards.append(deal_card())

        user_score = calculate_sum(user_cards)
        computer_score = calculate_sum(computer_cards)

        print(f"Your cards: {user_cards}, Current Score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        # Checking for instant Blackjack win
        if computer_score == 0:
            print(f"Computer's final hand: {computer_cards}, Final Score: {computer_score}")
            print("Computer has a Blackjack! You Lose. 😞\n")
            continue  # Restart game if replayed

        if user_score == 0:
            print("You have a Blackjack! You Win! 🎉\n")
            continue  # Restart game if replayed

        # User's turn
        while user_score < 21:
            choice_2 = input("Type 'y' to get another card, type 'n' to pass: ").lower()
            if choice_2 == "y":
                user_cards.append(deal_card())
                user_score = calculate_sum(user_cards)
                print(f"Your cards: {user_cards}, Current Score: {user_score}")
            else:
                break

        # If user busts
        if user_score > 21:
            print(f"You busted! Your final hand: {user_cards}, Score: {user_score}")
            print("You Lose. 😞\n")
            continue  # Restart game if replayed

        # Computer's turn
        while computer_score < 17:
            computer_cards.append(deal_card())
            computer_score = calculate_sum(computer_cards)

        print(f"Computer's final hand: {computer_cards}, Final Score: {computer_score}")

        # Determine the winner
        if computer_score > 21:
            print("Computer busted! You Win! 🎉\n")
        elif user_score > computer_score:
            print("You Win! 🎉\n")
        elif user_score < computer_score:
            print("You Lose. 😞\n")
        else:
            print("It's a draw! 😐\n")

# Start the game
blackjack()
