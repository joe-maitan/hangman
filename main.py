import sys
import random

from game import HangmanGame

if __name__ == '__main__':
    new_game = HangmanGame()

    new_game.prompt_user_difficulty()

    while new_game.is_running() != False:
        new_game.get_board()
        new_game.get_game_progress()
        new_game.get_user_input()

        
