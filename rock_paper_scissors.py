import random

rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""
paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""
scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

options = [rock, paper, scissors]
names = ["Rock", "Paper", "Scissors"] # Added for clearer text output

print("Welcome to Rock, Paper, Scissors")
player_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))

if player_choice >= 3 or player_choice < 0:
    print("Invalid choice. You lose.")
else:
    # Print the choices immediately
    print(f"You chose:\n{options[player_choice]}")
    
    computer_choice = random.randint(0, 2)
    print(f"Computer chose:\n{options[computer_choice]}")

    # Simplified win logic
    if player_choice == computer_choice:
        print("It's a draw!")
    elif (player_choice == 0 and computer_choice == 2) or \
         (player_choice == 1 and computer_choice == 0) or \
         (player_choice == 2 and computer_choice == 1):
        print(f"Success! {names[player_choice]} beats {names[computer_choice]}. You win!")
    else:
        print(f"Oh no! {names[computer_choice]} beats {names[player_choice]}. You lose!")