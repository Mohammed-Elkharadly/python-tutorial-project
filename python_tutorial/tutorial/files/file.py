# In addition you can specify if the file should be handled as binary or text mode
# "t" - Text - Default value. Text mode
# "b" - Binary - Binary mode (e.g. images)

# ----------------------------------------------------------------------------------

# Syntax:-
# To open a file for reading it is enough to specify the name of the file:
# "r" - Read - Default value. Opens a file for reading, error if the file does not exist
# with open("names.txt") as f:
# content1 = f.read()
# content2 = f.read(4) # 4 => Read at most size characters from stream.
# content3 = f.readline() # Read until newline or EOF.
# print(content1)
# print(content2)
# print(content3)
# loop through each line in the file
# for x in f:
#     # print(x, end="") # end="" prevents print from adding new line
#     print(x.strip())


# try:
#     with open("names.txt") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("the file you trying to read does not exist")

# ----------------------------------------------------------------------
# "a" - Append - Opens a file for appending, creates the file if it does not exist
# Append
# with open("hello.txt", "a") as file:
#     file.write("this file created by 'a' Append")
    # print(file.read()) # UnsupportedOperation: not readable

# ----------------------------------------------------------------------
# "w" - Write - Opens a file for writing, creates the file if it does not exist
# write
# with open("hi.txt", "w") as file:
#     file.write("this file created by 'w' create")

# ----------------------------------------------------------------------
# "x" - Create - Creates the specified file, returns an error if the file exists
# create
# with open("hi.txt", "x") as file:
#     file.write("this file created by 'x' create")

# if not os.path.exists("sayHi.txt"):
#     with open("sayHi.txt", "x") as f:
#         pass

# avoid the error if the file exist
# if os.path.exists("sayHi.txt"):
#     os.remove("sayHi.txt")
# else:
#     print("the file you want to delete does not exist")

# -----------------------------------------------

# with open("names.txt") as file:
#     content = file.read()

# with open("hi.txt", "w") as file:
#     file.write(content)
