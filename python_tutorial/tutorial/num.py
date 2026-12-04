
# There are three numeric types in Python:
# int
# float
# complex

# ______________________ integer ___________________________________
# integer type
# int_price = 100
# print(int_price)
# print(type(int_price))
# print(isinstance(int_price, int))

# ___________ built-in-functions for integr _______________________

# int()	Convert to integer
# print(int("12"))
# # abs()	Return absolute value
# print(abs(12)) #  distance between 0 and the given number regardless is it a negitave or positive <.....-10.-9.-8.-7.-6.-5.-4.-3.-2.-1.0.1.2.3.4.5.6.7.8.9.10.....>
# # divmod()	Return quotient and remainder
# print(divmod(12, 3)) # 4, 0) "4" is quotient and "0" is remainder
# # pow()	Calculate power
# print(pow(2, 4)) 
# # round()	Round a number
# print(round(12.7))  # round to the nearest integer
# # print("##".ljust(50, "."))
# ______________________ float ___________________________________
# float type
# float_price = 100.5
# print(float_price)
# print(type(float_price))
# print(isinstance(float_price, float))

# ___________ built-in-functions for float _______________________
# float()	Convert to float
# print(float(12))
# # abs()	Return absolute value
# print(abs(12.4)) #  distance between 0 and the given number regardless is it a negitave or positive <.....-10.-9.-8.-7.-6.-5.-4.-3.-2.-1.0.1.2.3.4.5.6.7.8.9.10.....>
# # divmod()	Return quotient and remainder
# print(divmod(12.5, 3.2)) # (3.0, 2.8999999999999995) "3.0," is quotient and "2.8999999999999995" is remainder
# # pow()	Calculate power
# print(pow(2, 4)) 
# # round()	Round a number
# print(float(round(12.7))) # round to the nearest float

# print("##".ljust(50, "."))
# # ______________________ complex ___________________________________
# # complex type
# complex_value = 5 + 3j
# print(complex_value) # (5-3j)
# print(complex_value.real) # 5.0
# print(complex_value.imag) # 3.0
# print(type(complex_value)) # <class 'complex'>
# print(isinstance(complex_value, complex)) # True
# print(complex_value.conjugate()) # Return the complex conjugate of its argument. (5-3j)

# ___________ built-in-functions for complex _______________________
# complex()	Create a complex number
# abs()	Return magnitude
# print(abs(5+3j)) # 5.830951894845301
# # pow()	Calculate power
# print(pow(5, 3j)) # (0.11566528789717596-0.9932882467721358j)

# ______________________ built-in-functions for math ___________________________________

# Return the absolute value of the argument.

# num_1 = 8
# num_2 = -8
# num_3 = 8.6
# print(abs(num_1)) # 8 , distance between 0 and 8
# print(abs(num_2)) # 8 , distance between 0 and -8
# print(abs(num_3)) # 8.6 , distance between 0 and 8.6

# print(math.pi) # 3.141592653589793
# print(math.sqrt(64)) # 8.0
# print(math.ceil(num_3)) # 9
# print(math.floor(num_3)) # 8