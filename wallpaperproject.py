import random
def get_user_choice():
    user_choice = str(input("Enter your choice (rock, paper, or scissors):")).lower()
    while user_choice not in ['rock', 'paper', 'scissors']:
        print("Invalid choice. Please enter either rock, paper, or scissors.")
        user_choice = input("Enter your choice (rock, paper, or scissors):").lower()
        return user_choice
    
    def get_computer_choice():
        return random.choice(['rock', 'paper', 'scissors'])
    
    def play_game():
        print("Welcome to Rock, Paper, Scissors!")
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        print("f You chose{user_choice}.")
        print("f computer chose{computer_choice}.")
        reslut = determine_winner(user_choice, computer_choice)
        print(reslut)