from typing import Any

# A set is a collection which is unordered, unchangeable*, and unindexed.
# Note: Sets are unordered, so you cannot be sure in which order the items will appear.

thisset: Any = {"apple", "banana", "cherry"}
print(thisset)

# Set items can be of any data type:
# Set items are unordered, unchangeable, and do not allow duplicate values.
set1 = {"apple", "banana", "cherry"}
set2 = {1, 5, 7, 9, 3}
set3 = {True, False, False}
print(set3)

# accessing items in set
for x in thisset:
  print(x)

print()

print("apple" in thisset) # True

# check the banana is not present in the set
print("banana" not in thisset) # False

# Once a set is created, you cannot change its items, but you can remove items and add new items.
thisset.add("orange")
print(thisset)

# To add items from another set into the current set, use the update() method
tropical = {"pineapple", "mango", "papaya"}
thisset.update(tropical)
print(thisset)

# The object in the update() method does not have to be a set, it can be any iterable object (tuples, lists, dictionaries etc.).
thislist = [1, 2, 3]
thistuple = (4, 5, 6)
thisdict = {"name": "saly", "job": "painter"}
thisset.update(thislist)
thisset.update(thistuple)
thisset.update(thisdict.values())
print(thisset)

# Note: The values True and 1 are considered the same value also False and 0 the same value in sets, and are treated as duplicates:
samevalue: Any = {1, True, 0, False}
print(samevalue) # it returns {0, 1}

# To remove an item in a set, use the remove(), or the discard() method.
# Note: If the item to remove does not exist, remove() will raise an error.
thisset.remove("apple")
print(thisset)

# Note: If the item to remove does not exist, discard() will NOT raise an error.
thisset.discard("balckberry") # balckberry not exist so no error
print(thisset)

# You can also use the pop() method to remove an item,
# but this method will remove a random item, so you cannot be sure what item that gets removed.
thisset.pop() # balckberry not exist so no error
print(thisset)

# thisset.clear() # clear all items
# print(thisset)


del thisset
# print(thisset) # no longer this variable exist

#  ____________________ set methods __________________________________
# Method	                Shortcut	        Description

a = {1, 2, 3}
b = {3, 4, 5}
c = {5, 6, 7}
x = {7, 8, 3}
y = {9, 10, 3, 7, 8}

# add()	 	                            Adds an element to the set
x.add(14)
print(x) # {8, 9, 14, 7}

# clear()	                  	        Removes all the elements from the set
x.clear()
print(x) # set()

# copy()	 	                          Returns a copy of the set
copiedSet = x.copy()
print(copiedSet) # {8, 9, 14, 7}

# difference()	            -	        Returns a set containing the difference between two or more sets
z = a.difference(b, c) # returns a new set, without the unwanted items
z = x - y - c # ... one set or more
print(z) # {1, 2}

# difference_update()	      -=	      Removes the items in this set that are also included in another, specified set
z = a.difference_update(b, c)       # Remove the items that exist in both sets, method removes the unwanted items from the original set.
a -= b | c  # ... one set or more    # update in place. we can not assign to a veriable
print(a) # {1, 2}
print(z) # None

# discard()	 	                        Remove the specified item
a.discard(1)
print(a) # {2}

# intersection()	           &	      Returns a set, the element/s that is exist in all sets. keeps the duplicate
z = a.intersection(b, c)
z = a & b & c
print(z) # {3}

# intersection_update()	     &=	      Removes the items in this set that are not present in other, specified set(s). keeps the duplicate
a.intersection_update(c, b)         # update in place. we can not assign to a veriable
a &= c | b # must all set has the same elemnt/s, after union it became 2 sets. {3}
a &= c & b # must all set has the same elemnt/s, this 3 sets. returns set() because it not exist in all 3 sets
print(a) # {3}

# isdisjoint()	 	                    Returns True if NO items of this set is present in another set
z = x.isdisjoint(y)
print(z) # False

# issubset()	               <=	      Returns True if all items of this set is present in another set
z = x.issubset(y)
z = x <= y
print(z) # True

 	# <	                              Returns True if all items of this set is present in another, larger set.
z = x < y                           # note: if the same set has the same elements and the same length it return False
print(z) # True

# issuperset()	             >=	      Returns True if all items of another set is present in this set
z = x.issuperset(y)
z = x >= y
print(z) # False

 	# >	                                Returns True if all items of another, smaller set is present in this set
z = x > y
print(z) # False

# pop()	 	                            Removes an element from the set
print(a) # {1, 2, 3}
a.pop()
print(a) # {2, 3}

# remove()	 	                        Removes the specified element
a.remove(2)
print(a) # {1, 3}

# symmetric_difference()	    ^	      Returns a set with the symmetric differences of two sets
z = a.symmetric_difference(b | c)
z = a ^ b | c
print(z) # {1, 2, 4, 5, 6, 7}

# symmetric_difference_update()	^=	  Inserts the symmetric differences from this set and another
a.symmetric_difference_update(b | c)
a ^= (b & c)   # update in place. we can not assign to a veriable
print(a) # {1, 2, 4, 5, 6, 7}

# union()	                  |       	Return a set containing the union of sets, no duplicate
z = a | b | c | x | y
z = a.union(b, c, x, y)
print(z)  # {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

# update()	                |=	      Update the set with the union of this set and others
a |= b | c | x | y                    # update in place
a.update(b, c, x, y)
print(a)  # {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

# ______________________ built-in-functions for tuple ___________________________________
a = {1, 2, 3, 4, 5, 6, 7, 8, 9}

# set()	Create a mutable set
b = set((2, 3, 4, 5))
print(type(b))

# frozenset()	Create an immutable set
x = frozenset(a)
# x[1] = 10
print(a) # this will return an error

# len()	Return number of elements
print(len(a))

# sorted()	Return sorted list
print(sorted(a))

# max()	Find largest element
print(max(a))

# min()	Find smallest element
print(min(a))

# all()	Check all elements
print(all(a))

# any()	Check any element
print(any(a))
