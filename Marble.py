
import random
print('Project - Trading game simulation / pseudo code')
startingMoney = 1000
rounds = 0
while True:
    userBet = int(input(f"You have ${startingMoney} remaning how much would you like to bet: "))

    marbleBag = ["green","green","green","green","green","black","white","red","red","red"]
    randomChooser = random.choice(marbleBag)

    if randomChooser == "green":
        startingMoney += userBet 
    elif randomChooser == "red":
        startingMoney -= userBet
    elif randomChooser == "black":
        startingMoney += userBet * 10
    elif randomChooser == "white":
        startingMoney -= userBet * 5
    
    rounds += 1
    if rounds == 3:
        break

print("YOU LOOSE")
print(startingMoney)
