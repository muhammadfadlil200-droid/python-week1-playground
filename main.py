"""
Project: AI Python Playground (Week 1)
Author: [Muhammad Fadlil]
Date: 12 Desember 2025
"""
from games import game
from tools.welcome import welcome_message

def main_menu():
    welcome_message()
    game.start()
if __name__ == "__main__":
    main_menu()
