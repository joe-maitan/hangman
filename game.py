import random
import re

from words import EASY_WORDS, HARD_WORDS


class HangmanGame():
    
    
    def __init__(self):
        self.tries = 6
        self.board = [
            ["_", "_", "_", "_", "_", "_", "_", "_", " ", " ", " ", " ", " ", " ",],
            ["|", " ", " ", " ", " ", " ", " ", "|", " ", " ", " ", " ", " ", " ",],
            ["|", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ",],
            ["|", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ",],
            ["|", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ",]
        ]

        self.word = None
        self.user_guesses = None
        self.attempted_guesses = None
        self.running = True

    
    def prompt_user_difficulty(self):
        while True:
            print(f"Would you like easy or hard words? (easy/hard)")
            difficulty = input()

            
            if difficulty == "easy":
                rand_index = random.randint(0, len(EASY_WORDS) - 1)
                self.word = EASY_WORDS[rand_index].upper()
                self.user_guesses = ["_" for _ in range(len(self.word))]
                self.attempted_guesses = []  # empty list where all words guessed will go
                break
            
            if difficulty == "hard":
                rand_index = random.randint(0, len(HARD_WORDS) - 1)
                self.word = HARD_WORDS[rand_index].upper()
                self.user_guesses = ["_" for _ in range(len(self.word))]
                self.attempted_guesses = []  # empty list where all words guessed will go
                break

            if difficulty != "easy" or difficulty != "hard":
                print(f"Error: Unrecognized command. Please enter 'easy' or 'hard'")

    
    def get_board(self):
        for i in range(len(self.board)):
            row = ""
            for j in range(len(self.board[0])):
                row += self.board[i][j]
            print(row)

        print()

    
    def update_board(self):
        if self.tries == 6:
            self.board[2][7] = "0"
            return
        
        if self.tries == 5:
            self.board[3][7] = "|"
            return
        
        if self.tries == 4:
            self.board[3][6] = "/"
            return
        
        if self.tries == 3:
            self.board[3][8] = "\\"
            return
            
        if self.tries == 2:
            self.board[4][6] = "/"
            return
        
        if self.tries == 1:
            self.board[4][8] = "\\"
            self.game_over()


    def get_game_progress(self):
        temp_word = " ".join(self.user_guesses)
        print(f"Word: {temp_word}")
        print()
        temp_guesses = " ".join(self.attempted_guesses)
        print(f"Letters guessed: {temp_guesses}")
        # print()


    def get_user_input(self):
        guess = ""

        while True:
            print(f"What would you like to guess?")
            guess = input().upper()

            if re.match(r"[A-Z]", guess) and len(guess) == 1:
                break
            else:
                print(f"Error: Unrecognized letter. Please try again. (Pick a letter A-Z)")

        if guess in self.word:
            for i in range(0, len(self.word)):
                if self.word[i] == guess:
                    self.user_guesses[i] = guess
        else:
            self.update_board()
            self.attempted_guesses.append(guess)
            self.tries -= 1

        if "_" not in self.user_guesses:
            self.user_won()


    def user_won(self):
        self.running = False
        print(f"\nCongrats! The word was {self.word}")
        self.get_board()
        self.get_game_progress()


    def game_over(self):
        self.running = False
        print(f"\nBetter luck next time!")
        print(f"The word was {self.word.upper()}")
        self.get_board()
        self.get_game_progress()
    

    def is_running(self):
        return self.running