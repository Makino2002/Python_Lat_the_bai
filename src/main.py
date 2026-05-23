import os
import sys

# Add root directory to python path for relative imports from src
current_path = os.path.dirname(os.path.abspath(__file__))
parent_path = os.path.dirname(current_path)
sys.path.append(parent_path)

from src.game import Game

if __name__ == "__main__":
    game = Game()
    game.run()
