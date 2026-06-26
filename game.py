import random 

import time

from getpass import getpass

def multiplayer():

    print("")
    rules = "player have to hide the screen while choosing"
    print(rules)
    print("")

    print("S. stone")
    print("P. paper")
    print("X. scissor")    
    player_1 = getpass("choose s ,p or x:")
    print("")

    print("1. Stone")
    print("2. Paper")
    print("3. scissor")

    player_2 = getpass("choose 1 ,2 or 3:")
    print("")

    if player_2  == "1" and player_1 == "p":
        print("player_1 choose : paper")
        print("player_2 choose : stone" )
        print("player_1 WON")
    elif player_2  == "1" and player_1 == "s":
        print("player_1 choose : stone")
        print("player_2 choose : stone" )
        print("DRAW")
    elif player_2  == "1" and player_1 == "x":
        print("player_1 choose : scissor")
        print("player_2 choose : stone")
        print("player_2 WON")


    if player_2  == "2" and player_1 == "p":
        print("player_1 choose : paper")
        print("player_2 choose : paper" )
        print("DRAW")
    elif player_2  == "2" and player_1 == "s":
        print("player_1 choose : stone")
        print("player_2 choose : paper" )
        print("player_2 WON")
    elif player_2  == "2" and player_1 == "x":
        print("player_1 choose : scissor")
        print("player_2 choose : paper" ) 
        print("player_1 WON")


    if player_2  == "3" and player_1 == "P":
        print("player_1 choose : paper")
        print("player_2 choose : scissor" )
        print("player_2 WON")
    elif player_2  == "3" and player_1 == "s":
        print("player_1 choose : stone")
        print("player_2 choose : scissor" )
        print("player_1 WON")
    elif player_2  == "3"and player_1 == "x":
        print("player_1 choose : scissor")
        print("player_2 choose : scissor" )
        print("DRAW")

    print("")
    print("")
    time.sleep(2)
    print("wanna play again")
    time.sleep(1)
    print("")
    print("")
    time.sleep(2)
    print("wanna play again")
    time.sleep(1)
    print("1. yes")
    print("2. no")
    choice = input("shoose 1 or 2")
    if choice == "1":
        mode()
    elif choice == "2":
        exit()


def computer():
    print("")
    time.sleep(2)
    choice = ["S","P","X"]
    computer = random.choice(choice)

    print("1. Stone")
    print("2. Paper")
    print("3. scissor")

    user = input("choose 1 ,2 or 3")
    print("")

    if user  == "1" and computer == "P":
        print("computer choose : paper")
        print("you choose      : stone" )
        print("YOU LOSE")
    elif user  == "1" and computer == "S":
        print("computer choose : stone")
        print("you choose      : stone" )
        print("DRAW")
    elif user  == "1" and computer == "X":
        print("computer choose : scissor")
        print("you choose      : stone" )
        print("YOU WON")


    if user  == "2" and computer == "P":
        print("computer choose : paper")
        print("you choose      : paper" )
        print("DRAW")
    elif user  == "2" and computer == "S":
        print("computer choose : stone")
        print("you choose      : paper" )
        print("YOU WON")
    elif user  == "2" and computer == "X":
        print("computer choose : scissor")
        print("you choose      : paper" ) 
        print("YOU LOSE")


    if user  == "3" and computer == "P":
        print("computer choose : paper")
        print("you choose      : scissor" )
        print("YOU WON")
    elif user  == "3" and computer == "S":
        print("computer choose : stone")
        print("you choose      : scissor" )
        print("YOU LOSE")
    elif user  == "3"and computer == "X":
        print("computer choose : scissor")
        print("you choose      : scissor" )
        print("DRAW")


    print("")
    print("")
    time.sleep(2)
    print("wanna play again")
    time.sleep(1)
    print("1. yes")
    print("2. no")
    choice = input("shoose 1 or 2")
    if choice == "1":
        mode()
    elif choice == "2":
        exit()


def mode():

    print("1. play with computer")
    print("2. play local with friend")
    print("3. exit")
    print("")
    choose = input("choose 1 ,2 or 3")
    if choose == "1":
        print("game starting..")
        computer()
    elif choose =="2":
        print("game starting")
        time.sleep(2)
        multiplayer()
    elif choose == "3":
        exit()



print("STONE  PAPER  SCISSOR")    
time.sleep(1)
print("loading...")
time.sleep(2)
print("loading...")
time.sleep(1)
print("game started")
start = input("press enter to start")
print("")

mode()






