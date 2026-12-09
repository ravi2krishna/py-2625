# Tuples 

# empty tuple 
empty_tuple = ()
print(empty_tuple)
print(type(empty_tuple))

empty_tuple = tuple()
print(empty_tuple)
print(type(empty_tuple))

# Numeric Data 
data = (10,20,30,40,50)
print(data)

# Mixed Data 
data = (10,20,30,"python","ai",9.5,True)
print(data)

data = (10,20,30,40,50)
print(data)

# first element 
first_element = data[0]
print(first_element)

last_element = data[-1]
print(last_element)

# unknown_element = data[10] # IndexError: tuple index out of range
# print(unknown_element)

# Slicing In Lists 
data = (10,20,30,40,50)
print(data)
print(data[1:3:1]) # 20, 30

# Access Individual Elements 
data = (10,20,30,40,50)
print(data[0])
print(data[1])
print(data[2])
print(data[3])
print(data[4])

# Access Individual Elements -> 10k elements
data = (10,20,30,40,50,10000)
print(data[0])
print(data[1])
print(data[2])
print(data[3])
print(data[4])
# print(data[9999])

for num in data:
    print(num)
    
# Apply * operator     
data = (10,20,35,40,55)
for num in data:
    print(num * 10) 
    
# Apply conditionals, get only even numbers
data = (10,20,35,40,55)
for num in data:
    if num % 2 == 0:
        print(num)
        
# Duplicated Allowed 
data = (10,10,10,20)
print(data)

# Insertion Order Preserved
data = (10,20,30,40,50)
print(data)

# Tuple Operations 
print(dir(data))