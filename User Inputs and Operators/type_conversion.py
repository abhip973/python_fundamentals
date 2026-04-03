# String to Integer
num_str = "27"
num_int = int(num_str)
print(num_int)
print(type(num_int))

# Integer to String
height_int = 32
height_str = str(height_int)
print(height_str)
print(type(height_str))

# Integer to Float
length_int = 322
length_float = float(length_int)
print(length_float)
print(type(length_float))

# Float to Integer
weight_float = 21.121
weight_int = int(weight_float)
print(weight_int)
print(type(weight_int))

# Type Error
weight_str = "Sixty"
weight_int = int(weight_str)  # invalid literal for int() with base 10: 'Sixty'
