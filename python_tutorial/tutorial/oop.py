# from typing import Any


# class Person:
#     species = "Human"  # Class property and it is shared by all objects
#     count = 0  # Class property: how many Person objects were created

#     def __init__(self, name: str, age: int):
#         self.name = name  # Instance property (public)
#         self.age = age
#         self._nickname = (
#             ""  # Protected: convention only (_), can still be accessed from outside
#         )
#         self.__score: int = (
#             0  # Private: name-mangled to _Person__score, hidden from outside
#         )
#         self.hobbies: Any = []  # Instance property: list of hobby strings
#         Person.count += 1  # Updates the shared counter

#     # Note: All methods must have self as the first parameter.
#     def greet(self):
#         print("Hello, my name is " + self.name)

#     # Methods Modifying Properties
#     def celebrate_birthday(self):
#         self.age += 1
#         print(f"Happy birthday! You are now {self.age}")

#     # ---------------------------------------------------------------
#     # Getter / Setter / Deleter (normal methods)
#     def get_score(self):
#         # Getter: returns the private score
#         return self.__score

#     def set_score(self, score: int):
#         # Setter: validates, then stores the score
#         if 0 <= score <= 100:  # checks score is in the allowed range
#             self.__score = score
#         else:
#             print("Score must be between 0 and 100")

#     def delete_score(self):
#         # Deleter: removes the private score attribute
#         del self.__score

#     # property(getter, setter, deleter) - the normal way (no decorator) to write john.score
#     score = property(get_score, set_score, delete_score)

#     # @property - same job as above, written with decorators (nickname example).
#     @property
#     def nickname(self):
#         # Getter: returns the protected nickname.
#         # Normal: get_nickname() or property(get, set, delete) does the same.
#         return self._nickname

#     @nickname.setter  # the name must match the getter
#     def nickname(self, value: str):
#         # Setter: stores the nickname. Normal: set_nickname(value) does the same.
#         if not value:  # checks the value is not empty
#             print("Nickname cannot be empty")
#             return
#         self._nickname = value

#     @nickname.deleter
#     def nickname(self):
#         # Deleter: resets the nickname. Normal: delete_nickname() does the same.
#         self._nickname = ""

#     @property
#     def status(self):
#         # Read-only (no setter): returns "Passed" or "Failed" from the score.
#         # Normal: get_status() does the same, @property only removes the ().
#         return "Passed" if self.__score >= 60 else "Failed"

#     # ---------------------------------------------------------------
#     # @classmethod - gets cls (the class) instead of self.
#     #   Normal: a plain function outside the class does the same,
#     #   but cls keeps subclasses working (Student.from_string returns a Student).
#     @classmethod
#     def from_string(cls, text: str):
#         # Factory method: builds a Person from "john-30". Returns a new object.
#         name, age = text.split("-")  # both are strings here
#         return cls(name, int(age))

#     @classmethod
#     def get_count(cls):
#         # Returns how many objects were created
#         return cls.count

#     # @staticmethod - gets neither self nor cls.
#     #   Normal: a plain function outside the class does the same,
#     #   static only groups it inside the class (and works without an object).
#     @staticmethod
#     def is_adult(age: int) -> bool:
#         # Returns True if age is 18 or more
#         return age >= 18

#     # ---------------------------------------------------------------
#     # Abstract method (normal way, no imports): the parent declares it, children must override it.
#     #   @abstractmethod (abc module) is stricter: it blocks creating the object. Needs an import.
#     def work(self) -> Any:
#         # Raises an error if a child class did not override it
#         raise NotImplementedError("Subclass must implement work()")

#     # ---------------------------------------------------------------
#     # __str__() - Returns a readable, user-friendly string representation of the object.
#     #              Called by str() and print().
#     def __str__(self):
#         return f"Person: {self.name}"

#     # __repr__() - Returns a detailed, developer-friendly string representation of the object.
#     #               Called by repr().
#     def __repr__(self):
#         return f"Person('{self.name}', {self.age})"

#     # __eq__() - Defines the behavior of the == operator.
#     #             Returns True if the objects are equal, otherwise False.
#     #             Returns NotImplemented if the comparison type is unsupported.
#     def __eq__(self, other: object) -> bool:
#         # Check whether other is an instance of the same class
#         if not isinstance(other, Person):
#             return NotImplemented
#         # other: It represents the other object being compared to.
#         return self.name == other.name and self.age == other.age

#     # __add__() - Defines the behavior of the + operator.
#     #              Returns the result of adding two objects.
#     #              Returns NotImplemented if the operation is unsupported.
#     def __add__(self, other: object) -> int:
#         if not isinstance(other, Person):
#             return NotImplemented
#         return self.age + other.age  # we also can use (-, *, /, //, +)

#     # __len__() - Defines the behavior of the built-in len() function.
#     #              Returns the length of the object as an integer.
#     def __len__(self):
#         return len(self.name)

#     # __lt__() - Defines the behavior of the < operator.
#     #             Returns True if the object is less than the other object, otherwise False.
#     #             Returns NotImplemented if the comparison type is unsupported.
#     def __lt__(self, other: object) -> bool:
#         if not isinstance(other, Person):
#             return NotImplemented
#         return self.age < other.age

#     # ---------------------------------------------------------------
#     # __contains__() - Defines the "in" operator.
#     #                   Returns True if the hobby exists, otherwise False.
#     def __contains__(self, hobby: str):
#         return hobby in self.hobbies

#     # __getitem__() - Defines obj[index].
#     #                  Returns the hobby at that index.
#     def __getitem__(self, index: int):
#         return self.hobbies[index]

#     # __iter__() - Called by for-loops. Returns an iterator over the hobbies.
#     #               __next__ is only needed if the object itself is the iterator.
#     def __iter__(self):
#         return iter(self.hobbies)

#     # __call__() - Makes the object callable like a function: john("hi")
#     def __call__(self, message: str):
#         print(f"{self.name} says {message}")

#     # __bool__() - Defines bool(obj) and "if obj:".
#     #               Returns True if the person has hobbies. Without it Python falls back to __len__.
#     def __bool__(self):
#         return len(self.hobbies) > 0

#     # __hash__() - Defines hash(obj). Needed for sets / dict keys because we defined __eq__.
#     #               Equal objects must have the same hash.
#     def __hash__(self):
#         return hash((self.name, self.age))

#     # __enter__() - Runs at the start of a "with" block.
#     #                Returns the object that "as" will hold.
#     def __enter__(self):
#         print("Enter")
#         return self

#     # __exit__() - Runs at the end of a "with" block, even if an error happened.
#     #               Used for cleanup.
#     def __exit__(self, exc_type: Any, exc_value: Any, traceback: Any):
#         print("Exit")


# # Inheritance: overriding + super() (needs a child class, so it can't live inside Person)
# class Student(Person):
#     def work(self):  # overrides Person.work
#         print(f"{self.name} studies")

#     def greet(self):  # overrides greet and extends it
#         super().greet()  # runs Person.greet first
#         print("I am a student")


# john = Person("john", 30)

# # Getter / Setter / Deleter (normal)
# john.set_score(85)
# print(john.get_score())  # 85
# john.score = 90  # property() calls set_score
# print(john.score)  # 90
# print(john.status)  # Passed (read-only, john.status = "x" gives AttributeError)

# # @property version
# john.nickname = "jo"
# print(john.nickname)  # jo
# del john.nickname  # calls the deleter
# print(repr(john.nickname))  # ''

# # Protected vs private
# # print(john._nickname)  # '' (works, but you should not touch it from outside)
# # print(john._Person__score)  # 90 (mangled name, still reachable)
# # print(john.__score)  # AttributeError

# # classmethod / staticmethod
# sara = Person.from_string("sara-35")
# print(sara.name, sara.age)  # sara 35
# print(Person.get_count())  # 2
# print(Person.is_adult(20))  # True

# # More magic methods
# print(bool(john))  # False (no hobbies yet)
# john.hobbies.append("chess")
# john.hobbies.append("football")
# print(bool(john))  # True
# print(john[0])  # chess
# for hobby in john:
#     print(hobby)  # chess, football
# print("chess" in john)  # True
# john("hi")  # john says hi
# print(len({john, Person("john", 30)}))  # 1 (same name and age, same hash)
# with john as p:
#     p.greet()  # Enter / Hello, my name is john / Exit

# # Overriding + abstract
# tomy = Student("tomy", 20)
# tomy.greet()  # Hello, my name is tomy / I am a student
# tomy.work()  # tomy studies
# john.work()  # NotImplementedError

# Not in this file: multiple inheritance (MRO) needs 2+ parents,
# dataclass and abc need imports.


# john = Person("john", 30)
# sara = Person("sara", 35)

# print(john == sara)  # True if all properties are identical otherwise False
# print(john + sara)  # 60
# print(len(john))  # 4
# print(john < sara)  # False
# x = sorted([john, sara])
# print(x[0].name)  # 30 is the first property

# print(john)  # because we used __str__ we can get Person: john
# print(repr(john))  # because we used __repr__ we can get Person('john', 30)

# print(john.name)  # john

# print(john.species)  # Human

# john.celebrate_birthday()  # Happy birthday! You are now 31
# # del Person.greet # Delete a method from a class.
# john.greet()  # Hello, my name is john

# # Modifying Class Properties
# john.name = "deo"
# print(john.name)  # deo

# # Modifying Class Properties
# john.age = 25
# print(john.age)  # 25


# class Company:
#     def __init__(self, employees: object):
#         self.employees = employees

#     # __contains__() - Defines the behavior of the "in" operator.
#     #                   Returns True if an item exists in the object, otherwise False.
#     def __contains__(self, name: Any):
#         return name in self.employees


# employees = Company(["Emil", "Tobias", "Linus"])

# print("Emil" in employees)  # True


# -----------------------------------------------------
# # Methods can accept parameters just like regular functions:
# class Calculator:
#     def add(self, a: int, b: int):
#         return a + b

#     def multiply(self, a: int, b: int):
#         return a * b

#     def subtract(self, a: int, b: int):
#         return a - b

#     def divide(self, a: int, b: int):
#         return a / b


# calc = Calculator()
# print(calc.add(5, 3))
# print(calc.multiply(13, 7))
# print(calc.subtract(40, 7))
# print(calc.divide(44, 4))


# ---------------------------------------------------------------
# inheritance
# Student(Person) equal to Student extends Pesron. in js
# class Student(Person):
#     # Note: Use the pass keyword when
#     # you do not want to add any other properties or methods to the class.
#     pass


# x = Student("Tomy", 30)
# print(x.name)  # Tomy
# print(x.age)  # 30


# class Worker(Person):
#     def __init__(self, name: str, age: int, job: str):
#         self.job = job
#         super().__init__(name, age)


# z = Worker("Noura", 30, "painter")
# print(z.name)  # Noura
# print(z.age)  # 30
# print(z.job)  # painter
# z.greet()  # Hello, my name is Noura

# ---------------------------------------------------------------
# Polymorphism: the same input diferent output or the same function with deferent behavior

# class Car:
#   def __init__(self, brand:str, model:str):
#     self.brand = brand
#     self.model = model

#   def move(self):
#     print("Drive!")

# class Boat:
#   def __init__(self, brand:str, model:str):
#     self.brand = brand
#     self.model = model

#   def move(self):
#     print("Sail!")

# class Plane:
#   def __init__(self, brand:str, model:str):
#     self.brand = brand
#     self.model = model

#   def move(self):
#     print("Fly!")

# car1 = Car("Ford", "Mustang")       #Create a Car object
# boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
# plane1 = Plane("Boeing", "747")     #Create a Plane object

# for x in (car1, boat1, plane1):
#   x.move() # Drive! Sail! Fly!

# ---------------------------------------------------------------
# Encapsulation: is a private property/ies cannot be access from outside the class
# use cases:
#       Data Protection: Prevents accidental modification of data
#       Validation: You can validate data before setting it
#       Flexibility: Internal implementation can change without affecting external code
#       Control: You have full control over how data is accessed and modified


# class Student:
#     def __init__(self, name: str):
#         self.name = name
#         self.__grade = 0

#     # we can also make methods private by using __methodName()
#     def __private_method(self):
#         print("private method")

#     def get_private(self):
#         return self.__private_method()

#     def set_grade(self, grade: int):
#         if 0 <= grade <= 100:
#             self.__grade = grade
#         else:
#             print("Grade must be between 0 and 100")

#     def get_grade(self):
#         return self.__grade

#     def get_status(self):
#         if self.__grade >= 60:
#             return "Passed"
#         else:
#             return "Failed"


# student = Student("Emil")
# student.set_grade(85)
# print(student.get_grade())
# print(student.get_status())
# student.get_private()

# -----------------------------------------------------------------------------
# inner class:
# Main reasons or use cases:
#       1. Organization: Keep related classes together.
#       2. Encapsulation: Group supporting functionality inside its main class.
#       3. Logical relationship: Show that one class belongs conceptually to another.
#       4. Avoid clutter: Avoid creating unnecessary top-level classes.

# Inner class	                        Needs __init__()?
# Has properties to initialize	            Yes
# Has no initialization requirements	    No
# Only contains methods	                    Usually no

# class Car:
#     def __init__(self, brand: str):
#         self.brand = brand
#         self.engine = self.Engine()

#     # Inner class
#     class Engine:
#         def start(self):
#             print("Engine started")


# car = Car("BMW")
# car.engine.start()  # Engine started


# #  ----------------------------------------------------------------------
# class LinkedList:
#     def __init__(self):
#         self.head = self.Node(10)

#     class Node:
#         def __init__(self, data: int):
#             self.data = data
#             self.next = None


# linked_list = LinkedList()
# print(linked_list.head.data)  # 10


# #  ----------------------------------------------------------------------
# class Computer:
#     def __init__(self):
#         self.cpu = self.CPU()

#     class CPU:
#         def process(self):
#             print("CPU processing...")


# computer = Computer()
# computer.cpu.process()  # CPU processing...


# #  ----------------------------------------------------------------------
# class Database:
#     class Config:
#         def __init__(self, host: str, port: int):
#             self.host = host
#             self.port = port

#     def __init__(self):
#         self.config = self.Config("localhost", 5432)


# db = Database()
# print(db.config.host)  # localhost
# print(db.config.port)  # 5432


# #  ----------------------------------------------------------------------
# class Parser:
#     def __init__(self):
#         self.token = self.Token("NUMBER", 100)

#     class Token:
#         def __init__(self, token_type: str, value: int):
#             self.token_type = token_type
#             self.value = value


# parser = Parser()
# print(parser.token.token_type)  # NUMBER
# print(parser.token.value)  # 100

# -----------------------------------------------------------------------------
