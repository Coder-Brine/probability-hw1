import random

dice = random.randint(1, 6)
print("you got: ", dice)
print("the probability of getting 6: ", 1 / 6)
if dice == 6:
    print("Game is started")
else:
    print("roll again")

