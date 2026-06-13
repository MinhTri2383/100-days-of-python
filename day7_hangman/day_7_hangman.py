import random
from day7_hangman.hangman_library import hangman_logo, hangman_figure

words = [
    "river", "cloud", "stone", "forest", "mirror", "thunder", "storm", "rain", "volcano", "tornado", "flood",
    "shadow", "flame", "branch", "wind", "ocean", "hurricane", "light", "lion", "eagle", "dragon", "elephant",
    "glass", "mountain", "thread", "circle", "silver", "gold", "bronze", "master", "card", "europe", "america"
]
words = [word.upper() for word in words]
chosen_word = random.choice(words)
# print(chosen_word)

live = 6
guessed = ""
guessing = ""
for letter in range(len(chosen_word)):
    guessing += "_"
    
print(hangman_logo)
print(hangman_figure[0])
    
while True:
    guess = input("Guess a letter: ").upper()

    if guess.isalpha() and len(guess) == 1:
        if guess in guessed:
            print("Already guessed!")
            continue
        
        elif guess in chosen_word:
            for letter in range(len(chosen_word)):
                if guess == chosen_word[letter]:
                    guessing = guessing[:letter] + guess + guessing[letter + 1:]
            
            print("Answer: " + guessing)
            if "_" not in guessing:
                print("YOU WIN")
                break
        
        else:
            print("Wrong!")
            live -= 1
            print(hangman_figure[6-live])

            if live > 1:
                print(f"You have {live} lives left")
            elif live == 1:
                print("You have 1 live left")
            else:
                print("YOU LOSE")
                break                
        print("==================================")
        
        guessed += guess
        print(f"Guessed: {guessed}")

    else:
        print("Invalid letter! Please type one alphabetical letter!")
        
print("GAME OVER")

































