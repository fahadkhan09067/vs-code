import random 
user_wins=0
computer_wins=0
options=["rock","paper","scissor"]
while True:
    user_input=input("Type Rock/Paper/Scissor or q to Quit: ").lower()
    if user_input=="q":
        print("goodbye!".title())
        break
    if user_input not in options:
        print('Invalid option')
        continue
        
    computer_picks=random.choice(options)
    print("Computer picks",computer_picks)
    if user_input==computer_picks:
        print("It's a Tie!")
        continue
    if user_input==options[0] and computer_picks==options[2]:
        print("You Wins!")
        user_wins+=1
    elif user_input==options[1] and computer_picks==options[0]:
        print("You Wins!")
        user_wins+=1
    elif user_input==options[2] and computer_picks==options[1]:
        print("You Wins!")
        user_wins+=1
    else:
        print("Computer Wins!")
        computer_wins+=1

print("You Wins",user_wins , " times.")
print("Computer Wins",computer_wins ," times.")
print("----thanks for using----".title())



