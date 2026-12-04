# write string
# You can use quotes inside a string, as long as they don't match the quotes surrounding the string.
# print("It's alright")
# print("He is called 'Johnny'")
# print('He is called "Johnny"')

# You can use three double quotes, 3 double quotes can be used for multiline.
a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
# print(a)

# or three single quotes
a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
# print(a)

# fromat string
st = "sara"
age = 30

dict1 = {"st": "sara", "age": "30"}

# txt0 = "my name is " + st + " I'm " + str(age)
# txt1 = "My name is {fname}, I'm {age}".format(fname="John", age=36)
# txt3 = "My name is {}, I'm {}".format("John", 36)
# txt2 = "My age is {1}, I'm {0}".format("John", 36)
# txt4 = "My name is %s , I'm %s" % (st, age)
# txt5 = "My age is {st}, I'm {age}".format(**dict1)
# txt6 = f"My name is {st} , I'm {age}"

# print(txt0)
# print(txt1)
# print(txt2)
# print(txt3)
# print(txt4)
# print(txt5)
# print(txt6)
# print(" \n")

# string methods

first = "i love\t python"
spaces = "    I love python      "
words = "apple,banana,cherry"

# Return a copy of the string converted to lowercase.
print(first.lower())
# Return a copy of the string converted to uppercase.
print(first.upper())
#  make the first character have upper case and the rest lower case..
print(first.capitalize())
# words start with uppercased characters and all remaining cased characters have lower case.
print(first.title())
# Convert uppercase characters to lowercase and lowercase characters to uppercase. if all upper will be lower and the oppsite
print(first.swapcase())
# Return a copy with all occurrences of substring old replaced by new.
print(first.replace("python", "javascript"))
# 1 is the count of the substring that will be replaced. no count replace all.
print(first.replace("o", "0", 1))
# Return the number of items in a container.
print(len(spaces))
# Return a copy of the string with leading and trailing whitespace removed. => trim() in js
print(len(spaces.strip()))
# Return a copy of the string with leading whitespace removed.             => trimStart() in js
print(len(spaces.lstrip()))
# Return a copy of the string with trailing whitespace removed.            => trimEnd() in js
print(len(spaces.rstrip()))
# Return a copy with the specified prefix removed if present. Python 3.9+.
print(first.removeprefix("i "))
# Return a copy with the specified suffix removed if present. Python 3.9+.
print(first.removesuffix(" python"))
# Replace tab characters (\t) with spaces. Default tab size is 8.
print(first.expandtabs())

# The center() method will center align the string, using a specified character (space is default) as the fill character.
# number includes the length of the string itself + specified character
print(first.center(30, "="))
# Return a right/left-justified string of length width. character (default is a space)
print("coffee".ljust(16, ".") + "1$".rjust(4))
# rjust => the word on the right character on the left.
print("muffin".ljust(16, ".") + "1$".rjust(4))
# ljust => the word on the left character on the right. length is including the word + characters
print("cheesecake".ljust(16, ".") + "1$".rjust(4, "_"))
# Pad a numeric string with zeros on the left, to fill a field of the given width.
print(first.zfill(30))

# index starts at 0 position
print(first[0])
# last index in a string
print(first[-1])
# 1 is the start, included, -1 is the last, -1 is not included in the returned result
print(first[1:])
# 1 is the start, included, to the end of string
print(first[1:])

# string.find(value, start, end), return index of the given value
# returns -1 if the value is not found.
print(first.find("love"))
# Return the index of the first occurrence. Raises ValueError if not found.
print(first.index("love"))
# Return the number of occurrences of a substring.
print(first.count("o"))
# Return the index of the last occurrence. Returns -1 if not found.
print(first.rfind("o"))
#  Return the index of the last occurrence. Raises ValueError if not found.
print(first.rindex("o"))

# case sensitive
print(first.startswith("I"))  # False
print(first.startswith("i"))  # True
print(first.endswith("N"))  # False
print(first.endswith("n"))  # True

# Checking string content (Boolean)
# True if all cased characters are lowercase.
print(first.islower())
# True if all cased characters are uppercase.
print(first.isupper())
# True if each word starts with an uppercase character and remaining cased characters are lowercase.
print(first.istitle())
# True if all characters are whitespace and the string is not empty.
print(first.isspace())
# True if all characters are alphabetic letters. No spaces or numbers.
print(first.isalpha())
# True if all characters are letters or numbers. No spaces or symbols.
print(first.isalnum())
# True if all characters are decimal digits (0-9 and other Unicode decimal digits).
print(first.isdecimal())
# True if all characters are digits, including some special Unicode digits.
print(first.isdigit())
# True if all characters are numeric, including fractions and other Unicode numeric characters.
print(first.isnumeric())
# True if all characters are ASCII characters.
print(first.isascii())
# True if the string is a valid Python identifier (variable name).
print(first.isidentifier())
# True if all characters are printable. Empty strings return True.
print(first.isprintable())

# Splitting and joining
list1 = ["I", "love", "Python"]
# Split the string into a list using whitespace as the default separator.
print(first.split())

# Split the string wherever the specified separator appears.
print(first.split("o"))

# 1 is the maximum number of splits.
print(first.split("o", 1))

# Split from the right side, with a maximum number of splits.
print(first.rsplit("o", 1))

# Split into a tuple: before, separator, and after the first occurrence.
print(first.partition("love"))

# Split into a tuple around the last occurrence.
print(first.rpartition("o"))

# Join iterable items into a string using the specified separator.
print(" ".join(list1))

# ______________________ built-in-functions for str ___________________________________
# str()	                     Convert to string
print(str(12))

# ascii()	                 Return ASCII representation
print(ascii("stringéñ日本🥶"))  # 'string\xe9\xf1\u65e5\u672c\U0001f976'

# chr()	                     Convert Unicode number to character
print(chr(97))  # a

# ord()	                     Convert character to Unicode number
print(ord("a"))  # 97

# format()	                 Format a value as a string
# Legal values: for format function
# Alignment (width 10)
# '<' - Left aligns the result (within the available space)
print(format(12, "<10"))  # '12        '  (left)

# '>' - Right aligns the result (within the available space)
print(format(12, ">10"))  # '        12'  (right)

# '^' - Center aligns the result (within the available space)
print(format(12, "^10"))  # '    12    '  (center)


# Sign handling
# '=' - Places the sign to the left most position
print(format(12, "=+10"))  # '+       12'  (sign leftmost)

# '+' - Use a plus sign to indicate if the result is positive or negative
print(format(12, "+"))  # '+12'

# '+' - Use a plus sign to indicate if the result is positive or negative
print(format(-12, "+"))  # '-12'

# '-' - Use a minus sign for negative values only
print(format(12, "-"))  # '12'
print(format(-12, "-"))  # '-12'

# ' ' - Use a leading space for positive numbers
print(format(12, " "))  # ' 12'  (leading space for positive)

# Thousands separators
# ',' - Use a comma as a thousand separator
print(format(1234567, ","))  # '1,234,567'

# '_' - Use a underscore as a thousand separator
print(format(1234567, "_"))  # '1_234_567'


# Number bases
# 'b' - Binary format
print(format(12, "b"))  # '1100'  (binary)

# 'c' - Converts the value into the corresponding unicode character
print(format(65, "c"))  # 'A'     (unicode char)

# 'd' - Decimal format
print(format(12, "d"))  # '12'    (decimal)

# 'o' - Octal format
print(format(12, "o"))  # '14'    (octal)

# 'x' - Hex format, lower case
print(format(255, "x"))  # 'ff'    (hex lower)

print(format(255, "X"))  # 'FF'    (hex upper)
# 'X' - Hex format, upper case

# Float formats
# 'e' - Scientific format, with a lower case e
print(format(1234.5678, "e"))  # '1.234568e+03'

# 'E' - Scientific format, with an upper case E
print(format(1234.5678, "E"))  # '1.234568E+03'

# 'f' - Fix point number format
print(format(1234.5678, "f"))  # '1234.567800'

# 'F' - Fix point number format, upper case
print(format(1234.5678, "F"))  # '1234.567800'

# 'g' - General format
print(format(1234.5678, "g"))  # '1234.57'

# 'G' - General format (using a upper case E for scientific notations)
print(format(1234.5678, "G"))  # '1234.57'

# 'n' - Number format
print(format(1234.5678, "n"))  # '1234.57'  (locale-aware)

# '%' - Percentage format
print(format(0.25, "%"))  # '25.000000%'

print(format(3.14159, ".2f"))  # '3.14'

print(format(1234567, ",.2f"))  # '1,234,567.00'

print(format(42, "08b"))  # '00101010'

print(format(255, "#x"))  # '0xff'

print(format(12345, "+010,d"))  # '+0,012,345'

# input()	                 Receive user input as a string
print(input("Enter a name: "))

# print()	                 Display output
print()

# len()	                     Return length
print(len("mohammed"))

# sorted()	                 Return sorted elements
print(sorted(("b", "g", "a", "d", "f", "c", "h", "e"), reverse=True))

# min()	                     Return smallest element
print(min(("b", "g", "a", "d", "f", "c", "h", "e")))

# max()	                     Return largest element
print(max(("b", "g", "a", "d", "f", "c", "h", "e")))
print()

# reversed()                 Return a reverse iterator
alpha = (
    "b",
    "g",
    "a",
    "d",
    "f",
    "c",
    "h",
    "e",
)  # not alphabetical it just revers the order
ralpha = reversed(alpha)
for x in ralpha:
    print(x)


# ____________________ rock paper scissors game ___________________________________
# playerChoice = input(
#     "Enter... \n 1 for Rock, \n 2 for Paper, or \n 3 for Scissors: \n\n"
# )  # Receive user input as a string

# player = int(playerChoice)

# if player < 1 or player > 3:
#     sys.exit("you must enter 1, 2, or 3.")

# class RPS(Enum):
#     ROCK = 1
#     PAPER = 2
#     SCISSOR = 3

# computerChoice = random.choice("123")

# computer = int(computerChoice)

# print(".".ljust(30, "."))
# print("you chose " + str(RPS(player)).replace("RPS.", "") + " .")
# print("python chose " + str(RPS(computer)).replace("RPS.", "") + " .")
# print(".".ljust(30, "."))

# if (
#     player == 1
#     and computer == 3
#     or player == 2
#     and computer == 1
#     or player == 3
#     and computer == 2
# ):
#     print("🎉 You Win!")
# elif player == computer:
#     print("😮 tie game")
# else:
#     print("🐍 python Win!")

# print()
# print(".".ljust(30, "."))
# print()


# # access enum properties and values
# print(RPS(1)) # RPS.ROCK
# print(RPS["ROCK"]) # RPS.ROCK
# print(RPS.ROCK) # RPS.ROCK
# print(RPS.ROCK.name, RPS.ROCK.value) # ROCK 1
