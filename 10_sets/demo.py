# sets 

# empty set 
empty_set = {} # This is dictionary, Empty Set Cannot be Created Using {}
print(empty_set)
print(type(empty_set))

empty_set = set()
print(empty_set)
print(type(empty_set))

# Numeric Data 
data = {10,20,30,40,50}
print(data)

# Mixed Data 
data = {10,20,30,"python","ai",9.5,True}
print(data)

data = {10,20,30,40,50}
print(data)

# first element 
# first_element = data[0] # TypeError: 'set' object is not subscriptable
# print(first_element)

# last_element = data[-1]
# print(last_element)

# Access Individual Elements -> 10k elements
data = {10,20,30,40,50,10000}
for num in data:
    print(num)

# Apply * operator     
data = {10,20,35,40,55}
for num in data:
    print(num * 10) 
    
# Apply conditionals, get only even numbers
data = {10,20,35,40,55}
for num in data:
    if num % 2 == 0:
        print(num)
        
# Duplicated Allowed 
data = {10,10,10,20}
print(data)

# Set Operations 
print(dir(data))
