#Rock_paper_scissors_Game_v2

import random

while(True):
        print("=" * 50)
        print("\tWelcome to Rock Paper Scissors Game")
        print("=" * 50)

        choices=["rock","paper","scissors"]
        user=input("Enter your Choice: rock, paper or scissors: ").lower()
        system=random.choice(choices)
        print("="*50)
        print("\tYou chose\t: ", user)
        print("\tSystem Chose: ",system)

        if user not in choices:
            print("\t\tInvalid Choice😬")
        elif user == system:
            print("\t\tIt's a Draw🤠")
        elif ((user == "rock" and system == "scissors") or
              (user == "paper" and system == "rock")or
              (user == "scissors" and system == "paper")):
            print("\t\tYou Win!🥳")
        else:
            print("\t\tYou Lose!🥺")
        print("=" * 50)

        play_again = input("\nPlay again? (yes/no): ").lower()

        if play_again != "yes":
            print("Thanks for Playing! Visit again later!")
            break