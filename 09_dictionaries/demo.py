# Dictionaries

# dicts 

# empty dict 
empty_dict = {}
print(empty_dict)
print(type(empty_dict))

empty_dict = dict()
print(empty_dict)
print(type(empty_dict))

# Numeric Data 
data = {1:10,2:20,3:30,4:40,5:50}
print(data)

# Mixed Data 
data = {1:10,2:20,3:30,"course1":"python","course2":"ai","gpa":9.5,"passed":True}
print(data)

data = {1:10,2:20,3:30,4:40,5:50}
print(data)

# first element 
# first_element = data[0] # KeyError: 0
first_element = data[1]
print(first_element)

last_element = data[5]
print(last_element)

# unknown_element = data[10] # KeyError 10: tuple index out of range
# print(unknown_element)


# Access Individual Elements 
data = {1:10,2:20,3:30,4:40,5:50}
print(data)

print(data[1])
print(data[2])
print(data[3])
print(data[4])
print(data[5])

# Access Individual Elements -> 10k elements
data = {1:10,2:20,3:30,4:40,5:50,100:5000}
print(data[1])
print(data[2])
print(data[3])
print(data[4])
# print(data[100])

data = {1:10,2:20,3:30,4:40,5:50,100:5000}
for key in data: # Only keys 
    print(key)
    
data = {1:10,2:20,3:30,4:40,5:50,100:5000}
for key in data: # Only values 
    print(data[key])
    
# Apply * operator     
data = {1:10,2:20,3:30,4:40,5:50,100:5000}
for key in data:
    print(data[key] * 10) 
    
# Apply conditionals, get only even numbers
data = {1:10,2:20,3:35,4:40,5:55}
for key in data:
    if data[key] % 2 == 0:
        print(data[key])
        
# Duplicated Values Allowed 
data = {1:10,2:10,3:10,4:20}
print(data)

# Duplicated Keys Nature 
data = {1:10,2:20,1:30,4:40}
print(data)

# Dictionaries keys can be immutable objects only
data = {1:10,2:20,3:30} # int is immutable
print(data)

data = {"one":10,"two":20,3:30} # string is immutable
print(data)

# data = {["one"]:10,["two"]:20,3:30} # list is mutable -> TypeError: unhashable type: 'list'
# print(data)

data = {("one","two"):10,("two"):20,3:30} # tuple is immutable 
print(data)

# dictionaries are mutable 
data = {1:10,2:20,3:30,4:40,5:50}
print(data)
data[1] = 100
print(data)

# Insertion Order Preserved 
data = {1:10,2:20,3:30} 
print(data)

# Real World Dictionaries
# https://media.licdn.com/dms/image/v2/D4D12AQGwOUMYbhUu-A/article-cover_image-shrink_720_1280/article-cover_image-shrink_720_1280/0/1682148646113?e=2147483647&v=beta&t=qeCSY5Ktzx2jkeq7suYaSBV_-OS_18P-yuabrIhNWcU

# Storing Students Info In Dictionary 
students = {"101":{},"102":{},"103":{}}
print(type(students))

students = {
    "101": {
        "fname": "Ravi",
        "lname": "Krishna",
        "username": "ravi",
        "courses": ["python","sql","aws"],
        "courses_prices": (10000,5000,20000),
        "fee_due_pending": False
    },
    "102": {
            "fname": "John",
            "lname": "Doe",
            "username": "john",
            "courses": ["aws","azure","devops"],
            "courses_prices": (10000,10000,20000),
            "fee_due_pending": True
        }
    
}
print(type(students))
print(students)

# Give Me Student 102 User Name 
print(students["102"]["username"])

# Give Me Student 102 Second Course
print(students["102"]["courses"])
print(type(students["102"]["courses"]))
print(students["102"]["courses"][1])


# Tuple Operations 
print(dir(students))