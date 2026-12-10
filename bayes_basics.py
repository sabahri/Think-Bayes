import pandas as pd
import numpy as np
from fractions import Fraction

# The Cookie Problem

'''
We have two bowls containing cookies, bowl 1 and bowl 2.
Bowl 1 contains 30 vanilla cookies and 10 chocolate cookies.
Bowl 2 contains 20 vanilla cookies and 20 chocolate cookies.

We choose a bowl at random, and pick up a cookie also at random. The cookie is vanilla.
What is the probability that it came form Bowl 1?
'''

# Bayes thm: P(B# | Flavor) = P(B#) * P(Flavor | B#) / P(Flavor)
# In this case, Flavor = Vanilla and B# = B1

# Build Dataframe
bowl = pd.DataFrame(index=['Bowl 1', 'Bowl 2'])

# Prior: 50% chance of choosing either B1 or B2
bowl['prior'] = 1/2, 1/2

# Likelihood, P(Vanilla | B#)
# B1: 30/40 = 3/4 vanilla cookies
# B2: 20/40 = 1/2 vanilla cookies
bowl['likelihood'] = 3/4, 1/2

marg_like = (bowl['prior'] * bowl['likelihood']).sum()

bowl['posterior'] = bowl['prior'] * bowl['likelihood'] / marg_like
#print(bowl)

# The Dice problem

'''
Suppose I have a box with a 6-sided die, an 8-sided die, and a 12-sided die.
I choose one of the dice at random, roll it, and report that the outcome is a 1. 
What is the probability that I chose the 6-sided die?
'''
dice = pd.DataFrame(index=[6, 8, 12 ])
dice['prior'] = Fraction(1,3)
dice['likelihood'] = Fraction(1,6), Fraction(1,8), Fraction(1,12)

dice['posterior'] = (dice['prior'] * dice['likelihood']) / (dice['prior'] * dice['likelihood']).sum()

#print(dice)

# The Monty Hall Problem

'''
The Monty Hall problem is based on a game show called Let’s Make a Deal. If you are a contestant on the show, here’s how the game works:

    The host, Monty Hall, shows you three closed doors – numbered 1, 2, and 3 – and tells you that there is a prize behind each door.

    One prize is valuable (traditionally a car), the other two are less valuable (traditionally goats).

    The object of the game is to guess which door has the car. If you guess right, you get to keep the car.

Suppose you pick Door 1. Before opening the door you chose, Monty opens Door 3 and reveals a goat. Then Monty offers you the option to stick with your original choice or switch to the remaining unopened door.

To maximize your chance of winning the car, should you stick with Door 1 or switch to Door 2?
'''

doors = pd.DataFrame(index=['Door 1', 'Door 2', 'Door 3'])
doors['prior'] = Fraction(1,3)

# Likelihood of revealing Door 3 given that the car is in Doors 1, 2, or 3, given the data we have collected
# If the car is behind Door 1, then there is a 50% chance the host chooses Door 3
# If the car is behind Door 2, there is a 100% chance the host chooses Door 3 since you already chose Door 1
# If the car is behind Door 3, there is 0% chance the host chooses Door 3
doors['likelihood'] = Fraction(1/2), 1, 0

doors['posterior'] = doors['prior'] * doors['likelihood'] / (doors['prior'] * doors['likelihood']).sum()

#print(doors)

### EXERCISES

'''
Suppose you have two coins in a box. 
One is a normal coin with heads on one side and tails on the other, and one is a trick coin with heads on both sides. 
You choose a coin at random and see that one of the sides is heads. What is the probability that you chose the trick coin?
'''

coins = pd.DataFrame(index=['Fair Coin', 'Trick Coin'])
coins['prior'] = Fraction(1,2)
coins['likelihood'] = Fraction(1/2), 1
coins['posterior'] = coins['prior'] * coins['likelihood'] / (coins['prior'] * coins['likelihood']).sum()
#print(coins)

'''
Suppose you meet someone and learn that they have two children. 
You ask if either child is a girl and they say yes. 
What is the probability that both children are girls?
'''

gender = pd.DataFrame(index=['Boy', 'Girl'])
gender['prior']