from random import randint
from random import choice


# 9-13. Dice: 

class Die:
  """Represent a die."""
  def __init__(self, sides=6):
    """Initialize the die."""
    self.sides = sides

  def roll_die(self):
    """Roll the die and print the result."""
    number = randint(1, self.sides)
    print(f"You rolled a {number}")


print("\n===============================")
die_6 = Die()

for i in range(10):
  die_6.roll_die()

print("\n")
die_10 = Die(10)

for i in range(10):
  die_10.roll_die()

print("\n")
die_20 = Die(20)

for i in range(10):
  die_20.roll_die()


# 9-14. Lottery: 
lottery_items = [
  1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
  "A", "B", "C", "D", "E"
]

winning_numbers = []

for i in range(4):
  winning_numbers.append(choice(lottery_items))

print("\n===============================")
print("The winning ticket is:")
for winning_number in winning_numbers:
  print(f"- {winning_number}")


# 9-15. Lottery Analysis: 
my_ticket = [1, 2, "A", "B"]

attempts = 0

while True:
  winning_numbers = []
  for i in range(4):
    winning_numbers.append(choice(lottery_items))

  attempts += 1
  if winning_numbers == my_ticket:
    break

print("\n===============================")
print(f"it took {attempts} attempts to win.")
print(f"The winning ticket is:")
for winning_number in winning_numbers:
  print(f"- {winning_number}")
