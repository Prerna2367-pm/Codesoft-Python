import random

def play_game():
    """
    Plays a single round of Rock-Paper-Scissors.
    Returns a tuple of (result_message, user_score_change, computer_score_change)
    """
    choices = ["rock", "paper", "scissors"]
    
    # Get user input and validate it
    user_choice = input("Choose rock, paper, or scissors: ").lower()
    while user_choice not in choices:
        user_choice = input("Invalid choice. Please choose rock, paper, or scissors: ").lower()
        
    # Get computer's choice
    computer_choice = random.choice(choices)
    
    print(f"\nYou chose: {user_choice.capitalize()}")
    print(f"Computer chose: {computer_choice.capitalize()}\n")
    
    # Determine the winner
    if user_choice == computer_choice:
        return "It's a tie!", 0, 0
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        return "You win!", 1, 0
    else:
        return "You lose!", 0, 1

def display_rules():
    """Display the game rules"""
    print("\n=== Rock-Paper-Scissors Rules ===")
    print("Rock beats Scissors")
    print("Scissors beats Paper")
    print("Paper beats Rock")
    print("================================\n")

def main():
    """
    Main function to run the Rock-Paper-Scissors game.
    """
    user_score = 0
    computer_score = 0
    
    print("Welcome to Rock-Paper-Scissors!")
    display_rules()
    
    while True:
        result, user_round_score, computer_round_score = play_game()
        print(result)
        
        user_score += user_round_score
        computer_score += computer_round_score
        
        print(f"\nCurrent Score: You - {user_score} | Computer - {computer_round_score}")
        
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            break
            
    print("\nThanks for playing!")
    print(f"Final Score: You - {user_score} | Computer - {computer_score}")
    
    # Determine final winner
    if user_score > computer_score:
        print("Congratulations! You won the game!")
    elif user_score < computer_score:
        print("Sorry! The computer won the game.")
    else:
        print("The game ended in a tie!")

if __name__ == "__main__":
    main()
