# Python projects
# Word  Guessing game
import random


playing = True

while playing:
    wordCategories = {
        "animals": [
            "eagle", "tiger", "zebra", "donkey", "kitten", "oyster", "panther", "unicorn", "wildcat",
            "penguin", "giraffe", "mammoth", "dolphin", "leopard", "octopus", "sparrow", "raccoon"
        ],
        "food": [
            "apple", "bread", "grape", "lemon", "mango", "wheat", "bakery", "candle", "pencil",
            "walnut", "cactus", "pumpkin", "biscuit", "avocado", "noodles", "sausage", "pretzel"
        ],
        "location": [
            "ocean", "river", "desert", "forest", "garden", "island", "temple", "galaxy", "tundra",
            "harbor", "meadow", "canyon", "glacier", "volcano", "prairie", "highway", "cottage"
        ],
        "things": [
            "chair", "flame", "house", "input", "joker", "noble", "piano", "quilt", "stone",
            "anchor", "engine", "hunter", "jacket", "ladder", "magnet", "nickel", "orange",
            "quartz", "rocket", "saddle", "umpire", "velvet", "wallet", "yellow", "zigzag"
        ]
    }

    randomCategory = random.choice(list(wordCategories.keys()))
    randomWord = random.choice(wordCategories[randomCategory])

    print("\n\nWELCOME TO HANGMAN\n")
    print("Type \"help\" if you do not know how to play the game.")
    print("Type \"quit\" to quit the game and end the code.")
    print("Type \"start\" to play the game when ready.\n")

    

    starting = True
    while starting:
        begin = input()

        if begin.lower().strip() == "help":
            print("\nHOW TO PLAY HANGMAN:\n"
                  "The computer will randomly select a secret word, and your goal is to figure out what it is before you run out of chances.\n"
                  "The word will be displayed to you as a series of blank spaces, one for each letter in the word.\n"
                  "On each turn, you will guess a single letter that you think might be in the word.\n"
                  "If your letter appears in the word, it will be revealed in its correct position (or positions, if it appears more than once).\n"
                  "If your letter does NOT appear in the word, you will use up one of your limited wrong guesses, and a piece of the hangman figure will be drawn.\n"
                  "Be careful, because too many wrong guesses will complete the hangman drawing, and you will lose the game!\n"
                  "You win by correctly guessing every letter in the word before the hangman drawing is completed.\n"
                  "Try to think strategically about which letters are most likely to appear, and good luck!\n")
        elif begin.lower().strip() == "start":
            print("Alright lets start!\n\n")

            guessedLetters = []
            wrongGuesses = 0
            maxWrongGuesses = 6
            gameOn = True

            while gameOn:
                display = ""
                for letter in randomWord:
                    if letter in guessedLetters:
                        display += letter + " "
                    else:
                        display += "_ "
                
                print("Category: ", randomCategory)
                print("Word: ", display)
                print("Wrong guesses remaining: ", maxWrongGuesses - wrongGuesses)

                guess = input("\nGuess a letter: ").lower().strip()

                if guess.lower().strip() == randomWord:
                    print("\n\nYOU WIN the word was ", randomWord)
                    gameOn = False
                elif len(guess) != 1 or not guess.isalpha():
                    print("Please enter a single letter.\n")
                elif guess in guessedLetters:
                    print("You already guessed that letter.\n")
                elif guess in randomWord:
                    guessedLetters.append(guess)
                    print("Good guess!\n")
                else:
                    guessedLetters.append(guess)
                    wrongGuesses += 1
                    print("Sorry, that letter is not in the word.\n")

                wordGuessed = True
                for letter in randomWord:
                    if letter not in guessedLetters:
                        wordGuessed = False

                if wrongGuesses >= maxWrongGuesses:
                    print("\nYOU LOSE! The word was: ", randomWord, "\n")
                    gameOn = False
                elif wordGuessed:
                    print("\nYOU WIN! You guessed the word: ", randomWord, "\n")
                    gameOn = False

            starting = False
        elif begin.lower().strip() == "quit":
            print("\n\nOk, hope you had fun, come back soon!!!")
            starting = False
            playing = False
        else:
            print("Not an option.\n")