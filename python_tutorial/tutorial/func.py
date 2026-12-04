# from typing import Any
import random
import sys
from enum import Enum

# def myFunc():

#     return "hello python"

# myFunc() # execute the function

# # save the function as a refrence
# refrence = myFunc
# print(f"refrence {refrence}")

# # save the value of the function
# returnedvalue = myFunc()
# print(f"returnedvalue {returnedvalue}")

# # for execution of a function we must use () when call it
# print(refrence(), "value")


# ----------------------------------------------------------------------
# function arguments/parameters
# default parameters value

# def add(num1: int = 0, num2: Any = 0):
#     if type(num1) is not int or type(num2) is not int:
#         print("value is not integer")
#         return 0
#     return num1 + num2


# print(add(2, 3.6))


# *args accept any numbers of argmunts
# def sum1(*nums: Any):
#     total = 0
#     for x in nums:
#         if len(nums) <= 0:
#             return
#         total += x
#     return total


# print(sum1(1, 2, 3, 4, 5, 6))

# ----------------------------------------------------------------------
# **kwargs works with dict()


# def func(**kwargs: Any):
#     print(kwargs)
#     print(type(kwargs))
#     name, job  = kwargs.values()
#     print(name)
#     print(job)


# func(name="nana", job="banana")

# ----------------------------------------------------------------------

# Recursion:
# Recursion is when a function calls itself.

# Every recursive function must have two parts:
# A base case - A condition that stops the recursion
# A recursive case - The function calling itself with a modified argument


# def countdown(n: int):
#     if n <= 0:  # base case
#         return "Done!"
#     else:
#         print(n)
#         countdown(n - 1)  # recursive case


# down = countdown(10)
# print(down)

# print(".......................................................................")


# def countup(n: int) -> int:
#     if n >= 9:  # base case
#         return n + 1
#     else:
#         total = n + 1
#         print(total)

#         return countup(total)  # recursive case


# up = countup(0)
# print(up)

# ----------------------------------------------------------------------
# scope and closure function
# rock paper scissor v3


def rps(name:str="john deo"):
    game_count = 0
    player_wins = 0
    python_wins = 0

    def play_RPS():
        nonlocal name
        nonlocal player_wins
        nonlocal python_wins

        class RPS(Enum):
            ROCK = 1
            PAPER = 2
            SCISSOR = 3

        playerChoice = input(
            f"\n{name} please enter... \n 1 for Rock, \n 2 for Paper, or \n 3 for Scissors: \n\n"
        )  # Receive user input as a string

        if playerChoice not in ["1", "2", "3"]:
            print(f"{name} please enter 1, 2, or 3 ")
            play_RPS()

        player = int(playerChoice)

        computerChoice = random.choice("123")

        computer = int(computerChoice)

        print(f"{name} chose {str(RPS(player)).replace('RPS.', '').title()} .")
        print(f"python chose {str(RPS(computer)).replace('RPS.', '').title()} .\n")

        def decide_winner(player: int, computer: int):
            nonlocal name
            nonlocal player_wins
            nonlocal python_wins
            if (
                player == 1
                and computer == 3
                or player == 2
                and computer == 1
                or player == 3
                and computer == 2
            ):
                player_wins += 1
                return f"🎉 {name}: you Win!\n"
            elif player == computer:
                return "😮 tie game\n"
            else:
                python_wins += 1
                return "🐍 python Win!\n"

        game_result = decide_winner(player, computer)

        print(game_result)

        nonlocal game_count
        game_count += 1

        print(f"game count: {game_count}")
        print(f"{name}'s wins: {player_wins}")
        print(f"python wins: {python_wins}\n")

        print(f"play again, {name}?")

        while True:
            playagain = input(" \nY for yes or \nN for no to quit\n")
            if playagain.lower() not in ["y", "n"]:
                continue
            else:
                break
        if playagain.lower() == "y":
            play_RPS()
        else:
            print("🎉🎉🎉🎉🎉")
            print("thanks for playing!")
            sys.exit(f"Bye {name}! 👋")

    return play_RPS


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Provides a personal game experience."
    )

    parser.add_argument(
        "-n",
        "--name",
        metavar="name",
        required=True,
        help="The name of the person playing the game.",
    )

    args = parser.parse_args()


    rock_paper_scissors = rps(args.name)

    rock_paper_scissors()


# ----------------------------------------------------------------------
# closure:
#  is a function having access to the scope of its parent function
#   after the parent function has returned

# global, nonlocal key word requried for updating data in different scopes

# Data type	            Mutable?	Can modify contents without global / nonlocal?
# int	                No	        No
# float	                No	        No
# complex	            No	        No
# bool	                No	        No
# str	                No	        No
# tuple	                No	        No
# list	                Yes	        Yes
# set	                Yes	        Yes
# dict	                Yes	        Yes


# def parent_func(person: str):
#     coins = 3

#     def play_game():
#         nonlocal coins
#         coins -= 1

#         if coins >= 1:
#             print(f"{person} has {coins} {'coins' if coins > 1 else 'coin'} left.")
#         else:
#             print(f"{person} out of coins.")

#     return play_game


# tommy = parent_func("Tommy")
# jenny = parent_func("jenny")

# tommy()
# tommy()
# tommy()
# jenny()
# jenny()
