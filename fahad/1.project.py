a="---------welcome to the quiz!!!--------".title()
print(a)
asking=input("Do You Want To Play Quiz: ").lower().strip()
if asking!="yes":
    quit()

print("let's get started to quiz!".title())

score=0

q1=input("What Is The Colour Of Apple?: ")
if q1.lower().strip()=="red":
    print("You are Correct!".title())
    score += 1
else:
    print("Incorrect!")

q2=input("How Many Colours does Rianbow have?: ")
if q2.strip()=="7":
    print("You are Correct!".title())
    score += 1
else:
    print("Incorrect!")
q3=input("What Is The Colour of Mango?: ")
if q3.lower().strip()== "yellow":
    print("you are correct!".title())
    score =+ 1
else:
    print("Incorrect!")
q4=input("what is your nation name: ").strip()
if q4.lower()=="india":
    print("You Are Correct!")
    score += 1
else:
    print("Incorrect!")



print("You Got " + str(score) + " Correct Out of Three Questions!")

print("Your Percentage is "+str((score/4)*100)+ "%.")

print("--------Thanks For Using------")








