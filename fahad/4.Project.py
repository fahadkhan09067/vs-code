name=input("Enter Your Name: ")
print( name," Welcome To this Adventure" )
answer=input("You are spawned to the another world , and is now on the road will you go right or left :").lower()

if answer=="right":

    q1=input("You came across to the river ,will you will swim or walk around the river :").lower()
    if q1=='swim':
        print("Oops there was a crocodile in the river ,You loose!")
    elif q1=="walk" :
        print('You exhausted,You loose!')  
    else:
        print("Invalid option")

elif answer=="left":
    a1=input("You came across to an stranger will you talk or ignore :").lower()

    if a1=='ignore':
        print("Oops the stranger were offended ,You loose!")
    elif a1=="talk" :
        print('You received the gold ,You win!')  
    else:
        print("Invalid option")

else:
    print("Invalid option")

print("----Thanks for Coperating------")

