import random

player = 0
computer = 0

print("===================\nRock Paper Scissors \n===================")

print("1) ✊\n2) ✋\n3) ✌️")

player = int(input("Pick a Number: "))
if (player == 1):
    print ("You Choose: '✊'")
elif(player == 2):
    print("You Choose: '✋'")
else:
    print("You Choose: '✌️'")

  

computer = random.randint(1,3)
if (computer == 1):
    print ("Computer Choose: '✊'")
elif(computer == 2):
    print("Computer Choose: '✋'")
else:
    print("Computer Choose: '✌️'")

if (player == computer):
    print("Its a Tie")
elif(player == 1 and computer == 3) or (player == 2 and computer == 1) or (player == 3 and computer == 2 ):
    print("You Win!")
else:
    print("Computer wins!")