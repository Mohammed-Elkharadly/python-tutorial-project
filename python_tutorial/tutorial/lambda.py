# from collections.abc import Callable
# from functools import reduce

# # def squared(num: int):
# #     return num * num


# # print(squared(2))

# # x: Callable[[int], int] = lambda num: num * 2


# # print(x(2))

# z: Callable[[int, int, int], int] = lambda a, b, c: a + b + c

# # print(z(10, 2, 5))

# # ---------------------------------------------------------------
# # HOFs higher order functions


# numbers = [3, 7, 12, 18, 20, 21]

# squared_nums = map(lambda num: num * num, numbers)

# print(list(squared_nums))

# filtered_nums = filter(lambda num: num % 2 != 0, numbers)

# print(list(filtered_nums))

# reduced_nums = reduce(lambda acc, curr: acc + curr, numbers)

# print(reduced_nums)

# names = ["dsdsdsd", "mmsmdlsmd", "mdmddfddfmds", "mdfdfmdmfdl0oxdcme"]

# char_count = reduce(lambda acc, curr: acc + len(curr), names, 0)

# print(char_count)



