# بازی سنگ کاغذ قیچی

import random
bazi=["sang","kaghaz","ghaychi"]
you_point=0
computer_point=0
shart_bazi=True
while(shart_bazi==True):
    you=input("enter sang/kaghaz/ghaychi : ")
    rand=random.randint(0,2)
    computer=bazi[rand]
    if(you=="sang" and computer=="kaghaz"):
        computer_point=computer_point+1
        print("you : "+you+"--->"+str(you_point))
        print("computer : "+computer+"--->"+str(computer_point))
    if(you=="sang" and computer=="ghaychi"):
        you_point=you_point+1
        print("you : "+you+"--->"+str(you_point))
        print("computer : "+computer+"--->"+str(computer_point))
    if(you=="kaghaz" and computer=="sang"):
        you_point=you_point+1
        print("you : "+you+"--->"+str(you_point))
        print("computer : "+computer+"--->"+str(computer_point))
    if(you=="kaghaz" and computer=="ghaychi"):
        computer_point=computer_point+1
        print("you : "+you+"--->"+str(you_point))
        print("computer : "+computer+"--->"+str(computer_point))
    if(you=="ghaychi" and computer=="kaghaz"):
        you_point=you_point+1
        print("you : "+you+"--->"+str(you_point))
        print("computer : "+computer+"--->"+str(computer_point))
    if(you=="ghaychi" and computer=="sang"):
        computer_point=computer_point+1
        print("you : "+you+"--->"+str(you_point))
        print("computer : "+computer+"--->"+str(computer_point))
    if(you_point==3 or computer_point==3) :
        shart_bazi=False
        if(you_point>computer_point) :
            print("you win     you : "+str(you_point)+"     computer : "+str(computer_point))
        else :
            print("you lose")