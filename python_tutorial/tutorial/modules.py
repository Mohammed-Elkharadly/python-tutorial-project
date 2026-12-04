# # import kansas


# # import sys
# # import math
# # import random
# # from enum import Enum
# # import os


# # for item in dir(sys):
# #     print(item)
# # print()
# # for item in dir(random):
# #     print(item)
# # print()
# # for item in dir(Enum):
# #     print(item)
# # print()
# # for item in dir(math) :
# #     print(item)
# # for item in dir(argparse) :
# #     print(item)


# # print(kansas.capital)
# # kansas.randomFunFact()


# def hello(name: str, lang: str):
#     greetings = {
#         "English": "Hello",
#         "Arabic": "مرحبا",
#         "German": "Hallo",
#     }
#     msg = f"{greetings[lang]} {name}!"
#     print(msg)


# if __name__ == "__main__":
#     import argparse

#     parser = argparse.ArgumentParser(description="Provides a personal greeting.")

#     parser.add_argument(
#         "-n",
#         "--name",
#         metavar="name",
#         required=True,
#         help="The name of the person to greet.",
#     )

#     parser.add_argument(
#         "-l",
#         "--lang",
#         metavar="language",
#         required=True,
#         choices=["English", "Arabic", "German"],
#         help="The language of the greeting.",
#     )

#     args = parser.parse_args()

#     hello(args.name, args.lang)
