import random
typer=input("Enter A Number: ").strip()
if typer.isdigit():
    typer=int(typer)
    if typer<=0:
        print("bye next time print larger number than 0").title()
        quit()
else:
    print("print a number next time ".title())
    quit()
random_number=random.randint(0,typer)
guesses=0
while True:
    guesses+=1
    user_guess=input("Make A Guess: ").strip()
    if user_guess.isdigit():
        user_guess=int(user_guess)
    else:
        print("print a number next time ".title())
        continue
    if user_guess==random_number:
        print("you got it!".title())
        break
    else:
        print("you typed incorrect!")
        if user_guess<random_number:
            print("you were below the correct guess number")
        else :
            print("You Are Above The Correct Number")
        

print("You Got Correct Guess in", guesses," guesses.")





    


