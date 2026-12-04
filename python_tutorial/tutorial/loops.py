import random
import sys
from enum import Enum

# value = 1

# while value <= 10:
#     print(value) # print first
#     value += 1 # then incerment

# output 1 2 3 4 5 6 7 8 9 10

# -----------------------------------------------------------------------------
# break key word: when reach specified value stop the loop

# while value <= 10:
#     print(value) # print first
#     if value == 5:
#         break # stop the loop at 5
#     value += 1 # then incerment

# output 1 2 3 4 5

# -----------------------------------------------------------------------------
# continue key word : when reach specified value, exclude that value from the loop and continue

# while value <= 10:
#     value += 1  # if we increment first it will start at 2 and end at 11.
#     if value == 5:
#         continue  # when reach 5 exclude it from the loop  and continue
#     print(value)  # then print
#     # break # if we used break here it will run the loop one time only. output: 2
# else:
#     # if the while loop condition no longer True
#     print("value is now equal to " + str(value))

# output:  2 3 4 6 7 8 9 10 11   value is now equal to 11

# -----------------------------------------------------------------------------
# loop over list
# names = ["apple", "banana", "cherry"]

# for x in names:
#     print(x)

# for x in names:
#     if x == "banana":
#         break  # stop the loop when reach banana
#     print(x)

# for x in names:
#     if x == "banana":
#         continue  # exclude banana and continue
#     print(x)

# output: apple  cherry

# -----------------------------------------------------------------------------
# loop over tuple
# myTuple = ("apple", "banana", "cherry")

# for x in myTuple:
#     print(x)

# print()

# for x in myTuple:
#     if x == "banana":
#         break  # stop the loop when reach banana
#     print(x)

# print()

# for x in myTuple:
#     if x == "banana":
#         continue  # exclude banana and continue
#     print(x)

# print()

# -----------------------------------------------------------------------------

# loop over string

# river = "Mississppi"

# for x in river:
#     print(x)

# output: M i s s i s s p p i

# -----------------------------------------------------------------------------

# The range() function can be called with 1, 2, or 3 arguments, using this syntax:
# range(start, stop, step)

# for x in range(10):  # start at position 0 by default "one argument"
#     print(x)

# print()

# for x in range(2, 10): # "two argument" start and stop
#     print(x)

# print()

# for x in range(1, 10, 2): # "three argument" start, stop and setp
#     print(x)

# print()

# -----------------------------------------------------------------------------
# nested loops
# names = ["David", "sara", "john"]
# actions = ["codes", "eats", "sleaps"]

# for name in names:
#     for action in actions:
#         print(name + " " + action + ".")

# for action in actions:
#     for name in names:
#         print(name + " " + action + ".")


# -----------------------------------------------------------------------------
# rock, paper, scissors game v2


def play_RPS():
    class RPS(Enum):
        ROCK = 1
        PAPER = 2
        SCISSOR = 3

    playerChoice = input(
        "\nEnter... \n 1 for Rock, \n 2 for Paper, or \n 3 for Scissors: \n\n"
    )  # Receive user input as a string

    if playerChoice not in ["1", "2", "3"]:
        print("you must enter 1, 2, or 3 ")
        play_RPS()

    player = int(playerChoice)

    computerChoice = random.choice("123")

    computer = int(computerChoice)

    print("\nyou chose " + str(RPS(player)).replace("RPS.", "") + " .")
    print("python chose " + str(RPS(computer)).replace("RPS.", "") + " .")

    if (
        player == 1
        and computer == 3
        or player == 2
        and computer == 1
        or player == 3
        and computer == 2
    ):
        print("🎉 You Win!")
    elif player == computer:
        print("😮 tie game")
    else:
        print("🐍 python Win!")

    print("play again?")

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
        sys.exit("Bye! 👋")


play_RPS()
