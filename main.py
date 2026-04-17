# Importing random module
import random

# Welcoming text
print("Welcome to Cipher Flux")
print("Here you will guess numbers.")

# Taking choice input from player and validate it
print("Choose difficulty: 1. Easy (1 - 10), 2. Medium (1 - 50), 3. Hard (1 - 100)")
choiceFromUser = int(input("Enter your choice: "))

def taking_and_checking_user_guess():
  while True:
    userGuess = int(input("Enter your guessed number: "))
    if userGuess == randomNumber:
      print("Hurrah! You have guessed right number")
      break
    elif userGuess < randomNumber:
      print("Number is low")
    elif userGuess > randomNumber:
      print("Number is high")

if (choiceFromUser == 1 or choiceFromUser == 2 or choiceFromUser == 3):
  # Easy level
  if choiceFromUser == 1:
    # Generating a random number
    randomNumber = random.randrange(1, 11)
    taking_and_checking_user_guess()
  
  # Medium level
  elif choiceFromUser == 2:
    # Generating a random number
    randomNumber = random.randrange(1, 51)
    taking_and_checking_user_guess()

  # Hard level
  if choiceFromUser == 3:
    # Generating a random number
    randomNumber = random.randrange(1, 101)
    taking_and_checking_user_guess()
    
else:
  # Throwing error
  raise ValueError("Wrong choice!")