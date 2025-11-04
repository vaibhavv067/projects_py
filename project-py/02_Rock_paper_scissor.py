# Rock,paper,sissor game by vaibhav

import random

choices=["rock", "paper","scissor"]

computer =random.choice(choices)

you=input("Enter your choice (stone / paper / scissor) or 'q' to quit: ")
 
print(F"\n  you choose:{you})")
print(F"\n  computer choose:{computer})\n")

if computer == you :
    print("Its as Draw")
elif (you == "rock" and computer == "scissor") or \
     (you == "scissor" and computer == "rock") or \
     (you ==  "rock" and computer == "paper"):
    print("You win!")

else:
    print("You lose!")
 