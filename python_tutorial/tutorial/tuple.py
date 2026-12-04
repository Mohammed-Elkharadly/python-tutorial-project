# # Tuples are used to store multiple items in a single variable.
# # A tuple is a collection which is ordered and unchangeable, and allow duplicate values.
# # Tuples are written with round brackets.
# # Tuple items are indexed, the first item has index [0], the second item has index [1] .

# thistuple = ("apple", "banana", "cherry")
# print(thistuple)

# # Tuples can also be created without the parentheses:
# thistuple = "apple", "banana", "cherry", "apple", "cherry"
# print(thistuple)
# print(len(thistuple))  # access tuple length

# # To create a tuple with only one item, you have to add a comma after the item, otherwise Python will not recognize it as a tuple.
# thistuple = ("apple",)
# print(thistuple)
# print(type(thistuple))

# # create an empty tuple
# thistuple = ()
# print(type(thistuple))

# # Tuple items can be of any data type:
# tuple1 = ("apple", "banana", "cherry")
# tuple2 = (1, 5, 7, 9, 3)
# tuple3 = (True, False, False)
# tuple4 = ("abc", 34, True, 40, "male", 4.4, 3j)
# print(tuple4)

# # It is also possible to use the tuple() constructor to make a tuple.
# thistuple = tuple(("apple", "banana", "cherry"))  # note the double round-brackets
# print(thistuple)

# # You can access tuple items by referring to the index number, inside square brackets:
# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[1])
# print(thistuple[-1])
# print(
#     thistuple[2:5]
# )  # The search will start at index 2 (included) and end at index 5 (not included).
# print(
#     thistuple[:6]
# )  # The search will start at index 2 (included) and end at index 6 (not included).
# print(
#     thistuple[2:]
# )  # By leaving out the end value, the range will go on to the end of the tuple.
# print(
#     thistuple[-4:-1]
# )  # Specify negative indexes if you want to start the search from the end of the tuple:

# # Check if an item exist
# if "apple" in thistuple:
#     print("Yes, 'apple' is in the fruits tuple")

# # since tuple unchangable, and we want to add new value/s we will turn it into list then turn it again into tuple
# thistuple = ("apple", "banana", "cherry")
# mylist: list[str] = list(thistuple)  # explicit annotation widens to str
# mylist.append("orange")
# mylist.extend(["hello", "world!"])
# newtuple = tuple(mylist)
# print(newtuple)
# print(type(newtuple))

# # Unpacking a Tuple => destructuring in JS
# (a, *b, c) = newtuple  # * like ... spread operator in JS
# print(a)
# print(b)
# print(c)

# # join tuples
# tuple5 = ("z", "a", "b", "c")
# tuple6 = (1, 2, 3)

# tuple7 = tuple5 + tuple6  # ('a', 'b', 'c', 1, 2, 3)
# tuple8 = (
#     tuple5 * 3
# )  # double the elemnts inside the tuple 3 times ('a', 'b', 'c', 'a', 'b', 'c', 'a', 'b', 'c')
# print(tuple8)

# # ___________________________ tuple methods _________________________________
# mytuple = (3, 1, 4, 1, 5)
# # count()	Returns the number of times a specified value occurs in a tuple
# print(mytuple.count(1))
# # index()	Searches the tuple for a specified value and returns the position of where it was found
# print(mytuple.index(4))

# # ______________________ built-in-functions for tuple ___________________________________

# # tuple()	Create a tuple
# # len()	    Return number of elements
# print(len(mytuple))

# # sorted()	Return sorted list
# print(sorted(mytuple))

# # reversed()	Return reverse iterator
# print(tuple(reversed(mytuple))) # not alphabetical it just revers the order

# # enumerate()	Return index and value
# for i, v in enumerate(mytuple):
#     print(i, v)

# # max()	    Find largest element
# print(max(mytuple))

# # min()	    Find smallest element
# print(min(mytuple))

# # sum()	    Calculate total
# print(sum(mytuple))

# # zip()	    Combine multiple iterables
# a = ("John", "Charles", "Mike")
# b = ("Jenny", "Christy", "Monica", 1, 2)  # 1, 2 are ignored
# x = zip(a, b)
# print(
#     tuple(x)
# )  # if one of the two tuple contain more items than the other it will be ignored
