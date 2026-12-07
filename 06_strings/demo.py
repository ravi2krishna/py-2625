# Strings 

# Single Line Strings: Use ' ' or " " 
data = "hello" # Recommended
print(data)
print(type(data))

data = 'hello' # Recommended
print(data)
print(type(data))

data = '''hello''' # Not Recommended
print(data)
print(type(data))

data = """hello""" # Not Recommended
print(data)
print(type(data))

# Multi Line Strings: Use """ """ or ''' ''' 
# define_python = 'Python is a high-level, general-purpose programming language. 
#         It emphasizes code readability, simplicity, and ease-of-writing 
#         with the use of significant indentation, "plain English" naming, 
#         an extensive ("batteries-included") standard library, and garbage collection.'

# print(define_python)
# print(type(define_python))

define_python = '''Python is a high-level, general-purpose programming language. 
        It emphasizes code readability, simplicity, and ease-of-writing 
        with the use of significant indentation, "plain English" naming, 
        an extensive ("batteries-included") standard library, and garbage collection.'''

print(define_python)
print(type(define_python))

define_python = """Python is a high-level, general-purpose programming language. 
        It emphasizes code readability, simplicity, and ease-of-writing 
        with the use of significant indentation, "plain English" naming, 
        an extensive ("batteries-included") standard library, and garbage collection."""

print(define_python)
print(type(define_python))

# When you use single quote in a string, enclose them in double quotes 
question = "how are you ?"
# answer = 'i'm fine' # SyntaxError
answer = "i'm fine"
print(answer)

# When you use double quote in a string, enclose them in single quotes 
question = "how are you ?"
# answer = "i"m fine" # SyntaxError
answer = 'i"m fine'
print(answer)

# When you use both single quotes and double quote in a string
question = "how are you ?"
# answer = 'i"m fine i'm fine' # SyntaxError
answer = '''i"m fine i'm fine''' 
answer = """i"m fine i'm fine"""
print(answer)

# Accessing Strings 
text = "python"
print(text)

# Access Character Using Index
# Positive Indexing
print(text[0])
print(text[1])

# Negative Indexing
print(text[-1])
print(text[-2])

# print(text[10]) # IndexError: string index out of range
print("=========")

# Access All Characters 
print(text[0])
print(text[1])
print(text[2])
print(text[3])
print(text[4])
print(text[5])

print("=========")

text = "python is language"
for character in text:
    print(character)
    
text = "34567898765432453676"
for num in text:
    print(num)
    
text = "asd123@@@@"
for num in text:
    print(num)
    
# Slicing 
text = "python"
print(text)

print(len(text))

print(text[::])
print(text[0:6:1])


                # 0   1 2  3  4  5
                # p   y t  h  o  n
                # -6 -5 -4 -3 -2 -1   

text = "python"
print(text[0:3:1]) # pyt 
print(text[0:3:2]) # pt
print(text[1:3:1]) # yt

print(text[-4:-1:1]) # tho 
print(text[-4:-1:-1]) # 
print(text[-4:-6:-1]) # ty

# String Repetition 
laugh = "Haha"
print(laugh)

hard_laugh = laugh * 5
print(hard_laugh)

# String Immutability 
greet = "hi"
print(greet)

print(greet[0]) # h -> H 
# greet[0] = 'H'
# print(greet[0]) # h -> H # TypeError: 'str' object does not support item assignment

# List Is Mutable Datatype 
greet = ['h','i']
print(greet[0])
greet[0] = 'H'
print(greet[0]) 


