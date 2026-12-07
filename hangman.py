import random
stages=[
r""""
   +---+
   |   |
       | 
       |
       |
       |
=========""",
r"""
   +---+
   |   |
   o   |
       | 
       | 
       |
=========""",
r"""
   +---+
   |   |
   o   |
   |   |
       | 
       |
=========""",
r"""
   +---+
   |   | 
   o   |
  /|  | 
       |
       |
=========""",
r"""
   +---+
   |   |
   o   |
  /|\  |
       |
       |
=========""",
r"""
   +---+
   |   |
   o   |
  /|\  |
  /    |
       |
=========""",
r"""
   +---+
   |   |
   o   |
  /|\  |
  / \  |
       |
=========""", 
]
with open("words.txt", "r") as file:
    lines = file.readlines()

words=[]
for line in lines:
    word =line.strip().lower()
    if len(word) >= 4 and word.isalpha():
        words.append(word)

while True:
    secret_word = random.choice(words)
    guessed_letters=set()
    mistakes=0
    while True:
        guess = input("Enter a letter:").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter:")
            continue
        guessed_letters.add(guess)
        if guess not in  secret_word:
            mistakes += 1
        display=""
        for letter in secret_word:
            if letter in guessed_letters:
               display += letter + " "
            else:
               display += "_ "
        print(stages[mistakes])
        print(display)
        print("Mistakes:", mistakes)
        if(mistakes==6):
            print(f"Game over!! The word was {secret_word}")
            break
        if "_" not in display:
            print("You got it")
            break
    again = input("Play again? (y/n):").lower()
    if again!="y":
        print("Thanks for playing!")
        break