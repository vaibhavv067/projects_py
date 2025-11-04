# code by vaibhav
# make a snake ,water,gun game using python  
'''
1 = snake
-1 = water
0 = gun
'''
import random

computer =random.choice([1,-1,0])
youstr= (input("Enter your choice: "))
youdict={"s":1,"w":-1,"g":-0}
reversedict= {1:"snake",-1:"water",0:"gun"}

you= youdict[youstr]

print(f"you choose: {reversedict[you]}\ncomputer choose: {reversedict[computer]}")


if(computer == you):
    print("its a draw")

else:
    if("computer ==-1 you ==1"):
        print("you win !")

    elif("computer ==-1 you == 0"):
        print("you lose! ")
    
    elif("computer == 1 you == -1"):
        print(" you lose!")

    elif("computer == 1 you == 0"):
        print("you win!")

    elif("computer ==0 you == -1 "):
        print("you win!")

    elif("computer ==0 you == 1"):
        print("youn lose!")


    else:
        print("somthing went wrong")