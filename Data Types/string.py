name = "Abhi"
text = "Hi, this is first line print"
char_text = 'A'
print(name)
print(text)
print(char_text)

print(type(name))
print(type(text))
print(type(char_text))

# String Indexing
print(name[0])  # Prints 1st character
print(name[-1])  # Prints last character

# String Slicing
text = "Python"
print(text[0:3])  # 3rd character not included
print(text[4:])  # From

# String Length
word = "Python"
print(len(word))

# String Concatenation
first_word = "Python"
second_word = "Fundamental"
print(first_word + " " + second_word)

# String Repetitions
word = "ha" * 3
print(word)

# String Methods
word = "hello world"
print(word.capitalize())
print(word.lower())
print(word.title())
print(word.upper())
