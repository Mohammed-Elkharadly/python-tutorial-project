# # Lists are one of 4 built-in data types in Python used to store collections of data,
# # the other 3 are Tuple, Set, and Dictionary, all with different qualities and usage.
# # List items are ordered by its assignment, changeable, and allow duplicate values.
# # List items are indexed, the first item has index [0], the second item has index [1] etc.
# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
# print(type(thislist))
# print(thislist[-1])
# thislist[1] = "blackcurrant" # update the second item in the list
# print(thislist)

# # Change the values "banana" and "cherry" with the values "bluebarry" and "watermelon":
# # last index 3 not included start at 1 position end at 2 position
# thislist[1:3] = ["blueberry", "watermelon"]
# print(thislist)

# # Change the second value by replacing it with two new values:
# thislist[1:2] = ["blackcurrant", "blackberry"]
# print(thislist)

# #  add new values without replacing any other value/s:
# thislist[0:0] = ["Tom", "David"]
# print(thislist)

# # delete from a list with key word del => stand for delete
# del thislist[0] # delete single value
# print(thislist)
# del thislist[0:3] # delete multiple values
# print(thislist)
# del thislist # thislist is no longer exist as a variable, and if we tried to access it will cause an error

# print("apple" in thislist) # check if an item exist: return True/False
# for x in thislist:
#     print(x) # print all items in the list
# print(".....................................................................")
# for i in range(len(thislist)):
#   print(thislist[i]) # print all items in the list

# # List items can be of any data type:
# list1 = ["apple", "banana", "cherry"]
# list2 = [1, 5, 7, 9, 3]
# list3 = [True, False, False]
# list4 = ["abc", 34, True, 40, "male"]

# constructorlist = list(("apple", "banana", "cherry")) # note the double round-brackets
# print(constructorlist)


# # ______________________ list methods ___________________________________
# list = ["banana"]
# # append()	                Adds an element at the end of the list
# list.append("apple")
# print(list)

# # clear()	                  Removes all the elements from the list
# list.clear()
# print(list)
# print(type(list))

# # copy()	                  Returns a copy of the list
# print(list.copy())

# # count()	                  Returns the number of elements with the specified value
# print(list.count("apple"))

# # extend()	                Add the elements of a list (or any iterable), to the end of the current list
# carss = ['Ford', 'BMW', 'Volvo']
# list.extend(carss)
# print(list)

# # index()	                  Returns the index of the first element with the specified value
# print(list.index("banana"))

# # insert()	                Adds an element at the specified position
# list.insert(1, "chery")
# print(list)

# # pop()	                    Removes the element at the specified position. default value is -1, which returns the last item
# list.pop(1)
# print(list)

# # remove()	                Removes the item with the specified value
# list.remove("banana")
# print(list)

# # reverse()	                Reverses the order of the list. not alphabetical It simply flips the order in place
# list.reverse()
# print(list)

# # sort()	                  Sorts the list in ascending order (alphabetical for strings) by Unicode code point value, and uppercase letters have lower code points than lowercase:
# list.sort()
# print(list)

# list.sort(key=str.lower) # lower case comes first by using key=str.lower
# print(list)

# list.sort(reverse=True)
# print(list)

# # A function that returns the 'year' value:
# def myFunc(e):
#   return e['year']

# cars = [
#   {'car': 'Ford', 'year': 2005},
#   {'car': 'Mitsubishi', 'year': 2000},
#   {'car': 'BMW', 'year': 2019},
#   {'car': 'VW', 'year': 2011}
# ]

# cars.sort(key=myFunc)
# print(cars)

# # ______________________ built-in-functions for list ___________________________________

# # list()	Create a list
# myList = ["apple", "banana", "chery", "bluebery"]
# ages = [5, 12, 17, 18, 24, 32]
# # len()	Return number of elements
# print(len(myList))
# print(len(ages))

# # sorted()	Return sorted list
# print(sorted(("b", "g", "a", "d", "f", "c", "h", "e"), reverse=True))


# # reversed()	Return reverse iterator
# alpha = ("b", "g", "a", "d", "f", "c", "h", "e") # not alphabetical it just revers the order
# ralpha = reversed(alpha)
# for x in ralpha:
#     print(x)

# # enumerate()	Return index and value
# for i, v in enumerate(myList):
#     print(i, v)
# # filter()	Filter elements
# def filterFunc(x: int):
#     return not x < 18
# adults = filter(filterFunc, ages)
# print(list(adults)) # convert the filter into list

# # map()	Apply a function to elements
# def mapFunc(n: str):
#     return len(n)
# length = map(mapFunc, myList)
# print(list(length))# convert the map into list

# # max()	Find largest element
# print(max(myList)) # note: largest alphabetical
# print(max(ages))

# # min()	Find smallest element
# print(min(myList)) # note: smallest alphabetical
# print(min(ages))

# # sum()	Calculate total
# print(sum(ages))

# # all()	Check all elements returns True if all items in an iterable are true,
# print(all(myList)) # If the iterable object is empty, the all() function also returns True.
# print(all(ages))

# # any()	Check any element returns True if any item in an iterable are true,
# print(any(myList))# If the iterable object is empty, the any() function will return False.
# print(any(ages))

# # zip()	Combine multiple iterables
# x = zip(myList, ages)
# print(list(x))

