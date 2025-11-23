import time
import random
import sys
stand = False
aceValues = ["1", "11"]
cardSuits = ["♠", "♦️", "♧", "♥︎"]
cardRanks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
def display_1card(rank1, suit1):
    print("┌─────────┐")
    print(f"│{rank1:<2}       │")
    print("│         │")
    print(f"│    {suit1[0]}    │")
    print("│         │")
    print(f"│       {rank1:>2}│")
    print("└─────────┘")
def display_2card(rank1, suit1, rank2, suit2):
    print("┌─────────┐", end="  ")
    print("┌─────────┐")
    print(f"│{rank1:<2}       │" ,end="  ")
    print(f"│{rank2:<2}       │")
    print("│         │", end="  ")
    print("│         │")
    print(f"│    {suit1[0]}    │", end="  ")
    print(f"│    {suit2[0]}    │")
    print("│         │", end="  ")
    print("│         │")
    print(f"│       {rank1:>2}│", end="  ")
    print(f"│       {rank2:>2}│")
    print("└─────────┘", end="  ")
    print("└─────────┘")
print("Welcome to blackjack!")
time.sleep(1)
while True:
    name = input("What is your name?")
    try:
        name = int(name)
    except:
        print("Hello, " + name +"!")
        break
    else:
        print("Use your actual name! (No numerical or special characters)")
time.sleep(0.5)
gameStart = input("Would you like to start a new game of blackjack? [y/n]")
if gameStart == "y":
    print("Game starting.")
    time.sleep(0.25)
    print("Game starting..")
    time.sleep(0.25)
    print("Game starting...")
    time.sleep(0.25)
    print("Game starting.")
    time.sleep(0.25)
    print("Game starting..")
    time.sleep(0.25)
    print("Game starting...")
    time.sleep(0.25)
    print("Making save file.")
    time.sleep(0.25)
    print("Making save file..")
    time.sleep(0.25)
    print("Making save file...")
    time.sleep(1)
    money = open("money.txt", "r+")
    if money.read() == "0":
        print("Because this is a new account (Or because you're broke), 1000 credits will be added to your balance!")
        money.seek(0)
        money.truncate()
        money.write("1000")
    else:
        print("You currently have", end=" ")
        money.seek(0)
        print(money.read(), end=" ")
        print("credits.")
    time.sleep(0.75)
    print("Your hand:")
    time.sleep(1)
    pc1rank = random.choice(cardRanks)
    pc2rank = random.choice(cardRanks)
    pc1suit = random.choice(cardSuits)
    pc2suit = random.choice(cardSuits)
    display_2card(pc1rank, pc1suit, pc2rank, pc2suit)
    time.sleep(2)
    if pc1rank == "A":
        pc1value = input("Would you like to take the Ace as 1 or 11?")
        pc1value = int(pc1value)
    elif pc1rank == "J" or pc1rank == "Q"  or pc1rank == "K" or pc1rank == "10":
        pc1value = 10
    else:
        pc1value = int(pc1rank)
    if pc2rank == "A":
        pc2value = input("Would you like to take the Ace as 1 or 11?")
        pc2value = int(pc2value)
    elif pc2rank == "J" or pc2rank == "Q" or pc2rank == "K" or pc2rank == "10":
        pc2value = 10
    else:
        pc2value = int(pc2rank)
    pTotalValue = pc1value + pc2value
    if pTotalValue > 21:
        print("You busted!")
        sys.exit()
    print("Dealers cards:")
    display_2card("?", "?", "?", "?")
    time.sleep(1)
    print("Money: ", end="")
    money.seek(0)
    print(money.read())
    bet = int(input("What would you like to bet? (Choose '0' to stand)"))
    money.seek(0)
    if bet == int(money.read()):
        print("ALL IN!!!")
    elif bet == 0:
        print("You stand!")
        time.sleep(1.5)
        bet = int(input("What would you like to bet as a stand?"))
        time.sleep(1)
        money.seek(0)
        if bet == int(money.read()):
            print("ALL IN!!!")
            time.sleep(1)
        print("Bet:", end=" ")
        print(bet)
        money.seek(0)
        currentMoney = int(money.read())
        currentMoney = currentMoney - bet
        currentMoney = str(currentMoney)
        money.seek(0)
        money.truncate()
        money.write(currentMoney)
        print("Remaining balance:", end=" ")
        money.seek(0)
        print(money.read())
        time.sleep(1)
        money.seek(0)
        currentMoney = int(money.read())
        print("The dealers' cards were...")
        time.sleep(1)
        dc1rank = random.choice(cardRanks)
        dc1suit = random.choice(cardSuits)
        dc2rank = random.choice(cardRanks)
        dc2suit = random.choice(cardSuits)
        display_2card(dc1rank, dc1suit, dc2rank, dc2suit)
        if dc1rank == "A":
            dc1value = int(random.choice(aceValues))
        elif dc1rank == "J" or dc1rank == "Q" or dc1rank == "K" or dc1rank == "10":
            dc1value = 10
        else:
            dc1value = int(dc1rank)
        if dc2rank == "A":
            dc2value = int(random.choice(aceValues))
        elif dc2rank == "J" or dc2rank == "Q" or dc2rank == "K" or dc2rank == "10":
            dc2value = 10
        else:
            dc2value = int(dc2rank)
        dealerSum = dc1value + dc2value
        while True:
            if dealerSum < 17:
                print("Because the dealers' sum is less than 17, they must hit")
                time.sleep(1)
                dNextRank = random.choice(cardRanks)
                dNextSuit = random.choice(cardSuits)
                display_1card(dNextRank, dNextSuit)
                time.sleep(3)
                if dNextRank == "A":
                    dNextValue = int(random.choice(aceValues))
                elif dNextRank == "J" or dNextRank == "Q" or dNextRank == "K" or dNextRank == "10":
                    dNextValue = 10
                else:
                    dNextValue = int(dNextRank)
                dealerSum += dNextValue
            elif dealerSum >= 21:
                print("The dealer busted!")
                time.sleep(1)
                print("You win!")
                time.sleep(1)
                print("You get double your bet!")
                currentMoney = 2 * int(bet) + int(currentMoney)
                money.seek(0)
                money.truncate()
                money.write(str(currentMoney))
                time.sleep(1)
                print("You now have", end=" ")
                money.seek(0)
                print(money.read(), end=" ")
                print("credits!")
                sys.exit()
            elif dealerSum >= 17:
                print("Since the dealer now has a sum equal to or less then 17, they stand.")
                time.sleep(2)
                if dealerSum < pTotalValue:
                    print("You win!")
                    time.sleep(1)
                    print("You get double your bet!")
                    currentMoney = 2 * int(bet) + currentMoney
                    money.seek(0)
                    money.truncate()
                    money.write(str(currentMoney))
                    time.sleep(1)
                    print("You now have", end=" ")
                    money.seek(0)
                    print(money.read(), end=" ")
                    print("credits!")
                    sys.exit()
                elif dealerSum == pTotalValue:
                    print("You and the dealer tied!")
                    time.sleep(1)
                    print("You get your bet back!")
                    currentMoney += bet
                    money.seek(0)
                    money.truncate()
                    money.write(str(currentMoney))
                    money.seek(0)
                    print("You now have", end=" ")
                    print(money.read(), end=" ")
                    print("credits!")
                    sys.exit()
                else:
                    print("You lost!")
                    time.sleep(1)
                    money.seek(0)
                    print("You now have", end=" ")
                    print(money.read(), end=" ")
                    print("credits!")
                    sys.exit()
    print("Bet:", end=" ")
    print(bet)
    money.seek(0)
    currentMoney = int(money.read())
    currentMoney = currentMoney - bet
    currentMoney = str(currentMoney)
    money.seek(0)
    money.truncate()
    money.write(currentMoney)
    print("Remaining balance:", end=" ")
    money.seek(0)
    print(money.read())
    time.sleep(1)
    while True:
        nextRank = random.choice(cardRanks)
        nextSuit = random.choice(cardSuits)
        print("Next card:")
        display_1card(nextRank, nextSuit)
        if nextRank == "A":
            nextValue = input("Would you like to take the Ace as 1 or 11?")
            nextValue = int(nextValue)
        elif nextRank == "J" or nextRank == "Q" or nextRank == "K" or nextRank == "10":
            nextValue = 10
        else:
            nextValue = int(nextRank)
        pTotalValue += nextValue
        if pTotalValue > 21:
            print("You busted!")
            print("You ended with ", end="")
            money.seek(0)
            print(money.read(), end=" ")
            print("credits!")
            sys.exit()
        action = input('Would you like to hit or stand? [h/s]')
        if action == "s":
            print("You stood!")
            break
        elif action == "h":
            print("You hit!")
    print("The dealers' cards were...")
    time.sleep(1)
    dc1rank = random.choice(cardRanks)
    dc1suit = random.choice(cardSuits)
    dc2rank = random.choice(cardRanks)
    dc2suit = random.choice(cardSuits)
    display_2card(dc1rank, dc1suit, dc2rank, dc2suit)
    if dc1rank == "A":
        dc1value = int(random.choice(aceValues))
    elif dc1rank == "J" or dc1rank == "Q"  or dc1rank == "K" or dc1rank == "10":
        dc1value = 10
    else:
        dc1value = int(dc1rank)
    if dc2rank == "A":
        dc2value = int(random.choice(aceValues))
    elif dc2rank == "J" or dc2rank == "Q" or dc2rank == "K" or dc2rank == "10":
        dc2value = 10
    else:
        dc2value = int(dc2rank)
    dealerSum = dc1value + dc2value
    while True:
        if dealerSum < 17:
            print("Because the dealers' sum is less than 17, they must hit")
            time.sleep(1)
            dNextRank = random.choice(cardRanks)
            dNextSuit = random.choice(cardSuits)
            display_1card(dNextRank, dNextSuit)
            time.sleep(1)
            if dNextRank == "A":
                dNextValue = int(random.choice(aceValues))
            elif dNextRank == "J" or dNextRank == "Q" or dNextRank == "K" or dNextRank == "10":
                dNextValue = 10
            else:
                dNextValue = int(dNextRank)
            dealerSum += dNextValue
        elif dealerSum >= 21:
            print("The dealer busted!")
            time.sleep(1)
            print("You win!")
            time.sleep(1)
            print("You get double your bet!")
            currentMoney = 2 * int(bet) + currentMoney
            money.seek(0)
            money.truncate()
            money.write(str(currentMoney))
            time.sleep(1)
            print("You now have", end=" ")
            money.seek(0)
            print(money.read(), end=" ")
            print("credits!")
            sys.exit()
        elif dealerSum >= 17:
            print("Since the dealer now has a sum equal to or less then 17, they stand.")
            time.sleep(2)
            if dealerSum < pTotalValue:
                print("You win!")
                time.sleep(1)
                print("You get double your bet!")
                currentMoney = 2 * int(bet) + currentMoney
                money.seek(0)
                money.truncate()
                money.write(str(currentMoney))
                time.sleep(1)
                print("You now have", end=" ")
                money.seek(0)
                print(money.read(), end=" ")
                print("credits!")
                sys.exit()
            elif dealerSum == pTotalValue:
                print("You and the dealer tied!")
                time.sleep(1)
                print("You get your bet back!")
                time.sleep(1)
                currentMoney += bet
                money.seek(0)
                money.truncate()
                money.write(str(currentMoney))
                money.seek(0)
                print("You now have", end=" ")
                print(money.read(), end=" ")
                print("credits!")
                sys.exit()
            else:
                print("You lost!")
                time.sleep(1)
                money.seek(0)
                print("You now have", end=" ")
                print(money.read(), end=" ")
                print("credits!")
                sys.exit()

else:
    print("Exiting game...")


