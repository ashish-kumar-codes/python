'''
STONE = 0
paper = 1
scissor =-1
'''
import random
computer=random.choice([0,-1,1])
you=input("ENTER YOUR CHOICE: ")
youDict={"s":-1,"S":0,"p":1}
reverseDICT={-1:"scissor",0:"STONE",1:"paper"}

YOU=youDict[you]
print(f"you choose: {reverseDICT[YOU]} and computer choose: {reverseDICT[computer]}")
if(computer==YOU):
    print("its DRAW")
else:
    if(computer==-1 and YOU==1):
        print("you lose")
    elif(computer==1 and YOU==0):
        print("you lose")
    elif(computer==0 and YOU==-1):
        print("you lose")
    elif(computer==1 and YOU==-1):
        print("you WIN")
    elif(computer==0 and YOU==1):
        print("you WIN")
    elif(computer==-1 and YOU==0):
        print("you WIN")
    else:
        print("something wrong")