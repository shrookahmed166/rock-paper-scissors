import random
import time

def rock_paper_scissors_game():
    print("="*50)
    print("        ROCK PAPER SCISSORS GAME FOR KIDS")
    print("="*50)
    time.sleep(0.5)
    
    choices = ["rock", "paper", "scissors"]
    emojis = {"rock": "✊", "paper": "✋", "scissors": "✌️"}
    
    player_score = 0
    computer_score = 0
    round_num = 1
    
    print("\nRules: First to 3 points wins!\n")
    
    while player_score < 3 and computer_score < 3:
        print(f"--- Round {round_num} ---")
        print(f"Score: You {player_score} - {computer_score} Computer\n")
        
        while True:
            player_choice = input("Choose: rock / paper / scissors: ").lower().strip()
            if player_choice in choices:
                break
            else:
                print("Invalid! Please type rock, paper, or scissors")
        
        computer_choice = random.choice(choices)
        
        print(f"\nYou chose: {player_choice} {emojis[player_choice]}")
        time.sleep(0.5)
        print(f"Computer chose: {computer_choice} {emojis[computer_choice]}")
        time.sleep(0.5)
        
        if player_choice == computer_choice:
            print("It's a TIE! 🤝\n")
        elif (player_choice == "rock" and computer_choice == "scissors") or \
             (player_choice == "scissors" and computer_choice == "paper") or \
             (player_choice == "paper" and computer_choice == "rock"):
            print("You WIN this round! 🎉\n")
            player_score += 1
        else:
            print("Computer WINS this round! 😅\n")
            computer_score += 1
        
        round_num += 1
        time.sleep(1)
    
    print("="*50)
    print("              GAME OVER!")
    print("="*50)
    print(f"Final Score: You {player_score} - {computer_score} Computer")
    
    if player_score > computer_score:
        print("\n🏆 CONGRATULATIONS! YOU WON THE GAME! 🏆")
    else:
        print("\n💻 Computer won! Try again!")

if __name__ == "__main__":
    rock_paper_scissors_game()