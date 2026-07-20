#Stone-Paper_Sissor Game :
import random

"""
1 for stone
-1 for paper
0 for sissor
"""

computer = random.choice([-1,0,1])
youstr=input ("Select :\n1.Stone\n2.Paper\n3.Sissor \nEnter Your Choice :")
youdict={"stone":1,"paper":-1,"sissor":0}
reversedict={1:"stone",-1:"paper",0:"sissor"}

you=youdict[youstr.lower()]

print(f"You Choose {reversedict[you]}\nComputer Choose {reversedict[computer]} ")

if computer==you :
    print("Its a Draw")
else :
    if computer ==1 and you ==-1:
        print("You Win")
    elif computer ==1 and you ==0 :
        print("You Lose")
    elif computer ==-1 and you ==1 :
        print("You Lose")
    elif computer ==-1 and you ==0 :
        print("You Win")
    elif computer == 0 and you ==1 :
        print("You Win")
    elif computer ==0 and you ==-1 :
        print ("You Lose")
    else :
        print("Something Went Wrong")