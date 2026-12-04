# from typing import Any

# Dictionaries are used to store data values in key:value pairs. like object in JS
# A dictionary is a collection which is ordered, changeable and do not allow duplicates.
# Duplicate values will overwrite existing values:
# NOTE: As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.
# Dictionaries are written with curly brackets, and have keys and values:
# The values in dictionary items can be of any data type:
# thisdict: dict[str, Any] = {
#     "brand": "Ford",
#     "electric": False,
#     "year": 1964,
#     "colors": ["red", "white", "blue"],
#     "addresses": {
#         "america": ["Newyork", "Los Angels"],
#         "german": ["Berlin", "Hamburg"],
#     },
# }
# print(thisdict)

# # can be referred/ to by using the key name.
# print(thisdict["brand"]) # access item
# thisdict["spead"] = "12m/h" # add item
# print(thisdict)  # {'brand': 'Ford', 'electric': False, 'year': 1964, 'colors': ['red', 'white', 'blue'], 'spead': '12m/h'}

# create a refrence will effect the main dict too if the refrence get modified or deleted. so we use copy() method instead
# myDict = thisdict
# myDict["brand"] = "BMW"
# print(myDict)   # {'brand': 'BMW', 'electric': False, 'year': 1964, 'colors': ['red', 'white', 'blue'], 'spead': '12m/h'}
# print(thisdict) # {'brand': 'BMW', 'electric': False, 'year': 1964, 'colors': ['red', 'white', 'blue'], 'spead': '12m/h'}

# Nested dict

# child1: dict[str, Any] = {
#   "name" : ["Emil", "Dave"],
#   "year" : 2004
# }
# child2: dict[str, Any] = {
#   "name" : "Tobias",
#   "year" : 2007
# }
# child3: dict[str, Any]= {
#   "name" : "Linus",
#   "year" : 2011
# }

# myfamily: dict[str, Any]= {
#   "child1" : child1,
#   "child2" : child2,
#   "child3" : child3
# }

# # normall access
# print(myfamily["child1"]["name"][1])
# # Safe access with default empty dict for chaining
# print(myfamily.get("child2", {}).get("name"))   
# # Prints the inner dict or {} if "child2" is missing
# print(myfamily.get("child2", {}))   

# # ______________________ dict methods ___________________________________

# # copy()	Returns a copy of the dictionary
# copiedDict = thisdict.copy() # not effect the main/original dict
# print(copiedDict)
# copiedDict["brand"] = "Mersades"
# print(copiedDict)

# good copy too
# copiedDict_2 = dict(thisdict)
# copiedDict_2["brand"] = "walx vagen"
# print(copiedDict_2)
# print(thisdict)

# # fromkeys()	Returns a dictionary with the specified keys and value
# fields = ["name", "email", "phone", "address"]
# record = dict.fromkeys(fields)  # all None
# # fill in as data arrives
# record["name"] = "Alice"
# record["email"] = "alice@example.com"
# # record["phone"] = "" # is still None → easy to detect missing fields
# print(record)

# # get()	Returns the value of the specified key
# print(thisdict.get("year"))

# # items()	Returns a list containing a tuple for each key value pair
# print(thisdict.items())

# # keys()	Returns a list containing the dictionary's keys
# print(thisdict.keys())

# # pop()	Removes the element with the specified key
# print(thisdict.pop("year"))

# # popitem()	Removes the last inserted key-value pair
# print(thisdict.popitem())

# # setdefault()	Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
# print(thisdict.setdefault("brand"))
# print(thisdict.setdefault("year", 1964))

# # update()	Updates the dictionary with the specified key-value pairs
# print(thisdict.update({"year": 1990})) # must have {} when update
# thisdict["brand"] = "Marcedes"
# print(thisdict)

# # values()	Returns a list of all the values in the dictionary
# print(thisdict.values())

# # clear()	Removes all the elements from the dictionary
# print(thisdict.clear())
# del thisdict["spead"]
# print(thisdict)


# # ______________________ built-in-functions for dict ___________________________________

# # dict()	    Create a dictionary
# this_dict = dict(name="John", age=36, country="Norway")
# print(this_dict)

# # len()	        Return number of key-value pairs
# print(len(this_dict))

# # sorted()	    Sort dictionary keys
# print(sorted(this_dict))

# # reversed()	Reverse dictionary key iteration
# print(dict(reversed(this_dict.items())))  # not alphabetical it just revers the order

# # iter()	    Create an iterator
# d = {"a": 1, "b": 2, "c": 3}

# it = iter(d)  # lazy iteration
# print(next(it))  # 'a'
# print(next(it))  # 'b'
# print(next(it))  # 'c'
# # print(next(it))  # StopIteration. returns error.
# for k in d:
#     print(k)  # direct
# for k in iter(d):
#     print(k)  # explicit iterator

# # enumerate()	Return index and key
# for i, v in enumerate(this_dict):
#     print(i, v)

# # zip()	        Combine keys and values
# a = ("John", "Charles", "Mike")
# b = ("Jenny", "Christy", "Monica", 1, 2)  # 1, 2 are ignored
# x = zip(a, b)
# print(dict(x)) # if one of the two tuple contain more items than the other it will be ignored
