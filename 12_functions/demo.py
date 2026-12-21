# Functional Programming 

# Without Functions 

# User One Wants To Calculate For Below Values 
num1 = 10
num2 = 5

# Arithmetic Operations 
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)

print("=" * 30)

# User Two Wants To Calculate For Below Values 
num1 = 20
num2 = 5

# Arithmetic Operations 
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)

print("=" * 30)

# User Three Wants To Calculate For Below Values 
num1 = 200
num2 = 50

# Arithmetic Operations 
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)

print("=" * 50)

# With Functions 

def math_ops():
    print(num1 + num2)
    print(num1 - num2)
    print(num1 * num2)
    print(num1 / num2)
    
# User One Wants To Calculate For Below Values 
num1 = 10
num2 = 5
math_ops() # Calling Function
print("=" * 30)
# User Two Wants To Calculate For Below Values 
num1 = 20
num2 = 5
math_ops() # Calling Function
print("=" * 30)
# User Three Wants To Calculate For Below Values 
num1 = 200
num2 = 50
math_ops() # Calling Function
print("=" * 50)

# Functions With Parameters 
def math_ops(num1,num2): # num1 & num2 are parameters 
    print(num1 + num2)
    print(num1 - num2)
    print(num1 * num2)
    print(num1 / num2)
    
#  # TypeError: math_ops() missing 2 required positional arguments: 'num1' and 'num2'
math_ops(10,5) # User1 10,5 are arguments 
print("=" * 30)
math_ops(20,5) # User2
print("=" * 30)
math_ops(200,50) # User3
print("=" * 30)

# Positional Arguments
def employee_info(emp_name,emp_email,emp_location):
    print(f"Hi {emp_name} your email is {emp_email} and work location is {emp_location}")
    
employee_info("Hyderabad","Ravi","ravi@gmail.com")

print("=" * 50)

employee_info("Ravi","ravi@gmail.com","Hyderabad")

print("=" * 50)

# Keyword Arguments
def employee_info(emp_name,emp_email,emp_location):
    print(f"Hi {emp_name} your email is {emp_email} and work location is {emp_location}")
    
employee_info(emp_location="Hyderabad",emp_name="Ravi",emp_email="ravi@gmail.com")

print("=" * 50)

# Without Default Arguments
def employee_info(emp_name,emp_email,emp_location,org_name):
    print(f"Hi {emp_name} your email is {emp_email} working for {org_name} at location {emp_location}")
    
employee_info(emp_location="Hyderabad",emp_name="Ravi",emp_email="ravi@gmail.com",org_name="IBM")
print("=" * 50)
employee_info(emp_location="Pune",emp_name="John",emp_email="john@gmail.com",org_name="IBM")
print("=" * 50)
employee_info(emp_location="Bangalore",emp_name="Mike",emp_email="mike@gmail.com",org_name="IBM")
print("=" * 50)

# With Default Arguments
def employee_info(emp_name,emp_email,emp_location,org_name="IBM"):
    print(f"Hi {emp_name} your email is {emp_email} working for {org_name} at location {emp_location}")
    
employee_info(emp_location="Hyderabad",emp_name="Ravi",emp_email="ravi@gmail.com")
print("=" * 50)
employee_info(emp_location="Pune",emp_name="John",emp_email="john@gmail.com")
print("=" * 50)
employee_info(emp_location="Bangalore",emp_name="Mike",emp_email="mike@gmail.com",org_name="TCS")
print("=" * 50)

# # With Default Arguments
# def employee_info(emp_name,emp_email,emp_location,org_name="IBM",emp_mobile): # Non-default argument follows default argument
#     print(f"Hi {emp_name} your email is {emp_email} working for {org_name} at location {emp_location}")
    
# With Default Arguments
def employee_info(emp_name,emp_email,emp_location,emp_mobile,org_name="IBM"): # Non-default argument follows default argument
    print(f"Hi {emp_name} your email is {emp_email} working for {org_name} at location {emp_location} and contact number is {emp_mobile}")
    
employee_info(emp_location="Bangalore",emp_name="Mike",emp_email="mike@gmail.com",org_name="TCS",emp_mobile=999999)
print("=" * 50)

# Without Arbitrary Positional Arguments
def add_numbers_one(n1):
    print(n1)
    
def add_numbers_two(n1,n2):
    print(n1+n2)
    
def add_numbers_three(n1,n2,n3):
    print(n1+n2+n3)
    
add_numbers_one(10)
add_numbers_two(10,20)
add_numbers_three(10,20,30)

# add_numbers_three(10,20,30,40,50,60,70,80,90,100)

print("=" * 50)

# With Arbitrary Positional Arguments
def add_numbers(*numbers):
    print(numbers) 

add_numbers(10)
add_numbers(10,20,30)
add_numbers(10,20,30,40,50,60,70,80,90,100)

def add_numbers(*numbers):
    total = 0
    for num in numbers:
        total += num 
    print(f"Total Sum is {total}")

add_numbers(10)
add_numbers(10,20,30)
add_numbers(10,20,30,40,50,60,70,80,90,100)


def profile(*info):
    print(info)
    
profile("ravi","krishna")
profile("ravi","krishna",9989898989)
profile("ravi","krishna",9989898989,False)

# Real world use case w.r.t Ecommerce Applications Cart Functionality 
def cart_total_value(*products):
    total = 0
    for product in products:
        total += product 
    print(f"Total Cart Value is ₹ {total}")

cart_total_value(268.98,599,1178)

print("=" * 50)

# Arbitrary Keyword Arguments
def profile(**info):
    print(info)
    
profile(fname="Ravi")
profile(fname="Ravi",lname="Krishna")
profile(fname="Ravi",lname="Krishna",mobile=90909090)

print("=" * 50)

def profile(**info):
    for data in info:
        # print(data) # key
        print(info[data]) # value 

profile(fname="Ravi",lname="Krishna",mobile=90909090)

print("=" * 50)

# Real World Use Case -> jan=3000, feb=4500, mar=9000
# Real World Use Case -> jan=3000, feb=4500, mar=9000, apr=6000
# Real World Use Case -> jan=3000, feb=4500, mar=9000, apr=6000, may=3000
# Requirement: Calculate Total Transaction Amount and Number Of Transactions Made

def bank_transactions(**transactions):
    print(transactions)
    total_transactions_value = 0
    number_of_transactions = 0
    for transaction in transactions:
        # total_transactions_value += transaction # TypeError: unsupported operand type(s) for +=: 'int' and 'str'
        total_transactions_value += transactions[transaction]
        number_of_transactions += 1
    print(f"Total Transactions Amount is {total_transactions_value} for {number_of_transactions} Transactions")

    
bank_transactions(jan=3000, feb=4500, mar=9000)
bank_transactions(jan=3000, feb=4500, mar=9000, apr=6000, may=3000)

# pid_101=[name,desc,quantity], feb=4500, mar=9000

print("=" * 50)

# Without return 
def add(a,b):
    a + b
    
add(100,200)

b = add(10,20)
print(b)

print(add(100,200))

# With return 
def add(a,b):
   return a + b
    
add(100,200)
print(add(100,200))

# Problem 
# def add(a,b):
#     print(a + b)
    
# # function composition 
# def sub(c,d,e): # add c & d then minus - e --> c + d - e
#     print(add(c,d) - e)

# sub(3,4,5) # TypeError: unsupported operand type(s) for -: 'NoneType' and 'int'

# Solution 
def add(a,b):
    return a + b
    
# function composition 
def sub(c,d,e): # add c & d then minus - e --> c + d - e
    print(add(c,d) - e)

sub(3,4,5)  

# return - make sure it's the last part of statement to be executed
def add(a,b):
    print("Calculation Started")
    return a + b
    print("Calculation Completed") # Code is structurally unreachable

print(add(10,20))

a = 50
a = 60
a = 70 
print(a)

# multiple return statements, first return will be considered
def math_ops(num1,num2):
    return num1 + num2
    return num1 - num2
    return num1 * num2

print(math_ops(2,3))

# multiple returns are present, and used with conditionals, you can control the flow 
def math_ops(num1,num2,operator):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    else:
        return "Invalid Operator"
    
print(math_ops(20,10,"+"))
print(math_ops(20,10,"-"))
print(math_ops(20,10,"*"))
print(math_ops(20,10,"/"))

print("=" * 50)

# Without Lambda 
def add(a,b):
    return a + b 
print(add(200,100))

print("=" * 50)

# With Lambda
# lambda arguments:expression
lambda a,b:a+b 
# IILE - print((lambda_function)(arguments))
print((lambda a,b:a+b )(1,2))
print((lambda a,b:a+b )(10,20))

print("=" * 50)

# Without Lambda 
def is_even_num(num):
    if num % 2 == 0:
        return True
    else:
        return False 
print(is_even_num(11))
print(is_even_num(12))

print("=" * 50)

# With Lambda
# lambda arguments:expression
lambda num:num % 2 == 0
# IILE - print((lambda_function)(arguments))
print((lambda num:num % 2 == 0)(2))
print((lambda num:num % 2 == 0)(3))
print((lambda num:num % 2 == 0)(4))

print("=" * 50)

# Without Higher Order Functions - map()
# Write a script/program to take a list of numbers and return the square of list of numbers
# [1,2,3,4,5]   ==>     [1,4,9,16,25]
def square_list(numbers):
    squared_list = []
    for num in numbers:
        squared_list.append(num * num)
    return squared_list
print(square_list([1,2,3,4,5]))

print("=" * 50)

# With Higher Order Functions - map()
# Write a script/program to take a list of numbers and return the square of list of numbers
# [1,2,3,4,5]   ==>     [1,4,9,16,25]
# map(function,Iterable) 
map((lambda num:num * num),[1,2,3,4,5]) 
print(map((lambda num:num * num),[1,2,3,4,5]))
print(list(map((lambda num:num * num),[1,2,3,4,5])))

print("=" * 50)

# Real World Use Case Of Working with Lambda & Higher Order Functions 
products = [
    {"name": "Laptop", "price": 80000, "discount": 10},
    {"name": "Phone", "price": 50000, "discount": 5},
    {"name": "Headphones", "price": 2000, "discount": 15},
    {"name": "Charger", "price": 1500, "discount": 0},
    {"name": "Camera", "price": 30000, "discount": 20},

    {"name": "Tablet", "price": 25000, "discount": 10},
    {"name": "Monitor", "price": 12000, "discount": 8},
    {"name": "Keyboard", "price": 2000, "discount": 5},
    {"name": "Mouse", "price": 1000, "discount": 0},
    {"name": "Printer", "price": 15000, "discount": 12},

    {"name": "Smartwatch", "price": 7000, "discount": 18},
    {"name": "Speaker", "price": 3500, "discount": 10},
    {"name": "PowerBank", "price": 1800, "discount": 7},
    {"name": "Router", "price": 2500, "discount": 5},
    {"name": "HardDisk", "price": 6000, "discount": 15},

    {"name": "SSD", "price": 5500, "discount": 20},
    {"name": "Webcam", "price": 2200, "discount": 10},
    {"name": "Microphone", "price": 3000, "discount": 12},
    {"name": "Projector", "price": 40000, "discount": 25},
    {"name": "Drone", "price": 75000, "discount": 30},

    {"name": "TV", "price": 45000, "discount": 18},
    {"name": "GamingConsole", "price": 38000, "discount": 15},
    {"name": "VRHeadset", "price": 20000, "discount": 22},
    {"name": "GraphicsCard", "price": 65000, "discount": 10},
    {"name": "Motherboard", "price": 12000, "discount": 8}
]

# Assume In Real World You Have 50k Product Records 
# Requirement: Give Prices After Applying discounts
# {"name": "Laptop", "price": 80000, "discount": 10}
# How To Do Style 
prices_after_discount = []

for product in products:
    print(product)
    
    price = product['price']
    print("Price Of Product: ",price)
    
    discount = product['discount']
    print("Discount On Product: ",discount)
    
    price_after_discount = price - price * discount / 100
    print("Price Of Product After Discount: ",price_after_discount)
    
    # add discounted prices 
    prices_after_discount.append(price_after_discount)
    
    print("Prices After Applying Discounts: ",prices_after_discount)
    
print("=" * 50)


# Assume In Real World You Have 50k Product Records 
# Requirement: Give Prices After Applying discounts
# {"name": "Laptop", "price": 80000, "discount": 10} 
# What To Do Style

print(list(map((lambda product:product['price'] - product['price'] *  product['discount'] / 100),products)))

print("=" * 50)

# Without Higher Order Function 
# Write a script/program to take a list of numbers and return the even list of numbers 
# [1,2,3,4,5,6,7,8,9,10]    ==>     [2,4,6,8,10]
def even_list(numbers):
    evened_list = []
    for num in numbers:
        if num % 2 == 0:
            evened_list.append(num)
    return evened_list
print(even_list([1,2,3,4,5,6,7,8,9,10]))

print("=" * 50)

# With Higher Order Function - filter()
# Write a script/program to take a list of numbers and return the even list of numbers 
# [1,2,3,4,5,6,7,8,9,10]    ==>     [2,4,6,8,10]
# filter(function,Iterable)
filter((lambda num:num%2==0),[1,2,3,4,5,6,7,8,9,10])
print(filter((lambda num:num%2==0),[1,2,3,4,5,6,7,8,9,10]))
print(list(filter((lambda num:num%2==0),[1,2,3,4,5,6,7,8,9,10])))

print("=" * 50)

# Real World Use Case Of Working with Lambda & Higher Order Functions 
products = [
    {"name": "Laptop", "price": 80000, "discount": 10},
    {"name": "Phone", "price": 50000, "discount": 5},
    {"name": "Headphones", "price": 2000, "discount": 15},
    {"name": "Charger", "price": 1500, "discount": 0},
    {"name": "Camera", "price": 30000, "discount": 20},

    {"name": "Tablet", "price": 25000, "discount": 10},
    {"name": "Monitor", "price": 12000, "discount": 8},
    {"name": "Keyboard", "price": 2000, "discount": 5},
    {"name": "Mouse", "price": 1000, "discount": 0},
    {"name": "Printer", "price": 15000, "discount": 12},

    {"name": "Smartwatch", "price": 7000, "discount": 18},
    {"name": "Speaker", "price": 3500, "discount": 10},
    {"name": "PowerBank", "price": 1800, "discount": 7},
    {"name": "Router", "price": 2500, "discount": 5},
    {"name": "HardDisk", "price": 6000, "discount": 15},

    {"name": "SSD", "price": 5500, "discount": 20},
    {"name": "Webcam", "price": 2200, "discount": 10},
    {"name": "Microphone", "price": 3000, "discount": 12},
    {"name": "Projector", "price": 40000, "discount": 25},
    {"name": "Drone", "price": 75000, "discount": 30},

    {"name": "TV", "price": 45000, "discount": 18},
    {"name": "GamingConsole", "price": 38000, "discount": 15},
    {"name": "VRHeadset", "price": 20000, "discount": 22},
    {"name": "GraphicsCard", "price": 65000, "discount": 10},
    {"name": "Motherboard", "price": 12000, "discount": 8}
]

# Assume In Real World You Have 50k Product Records 
# Requirement: Find the Premium Products i.e product with price above 25000
premium_products = []
for product in products:
    price = product['price']
    if price > 25000:
        print(product)
        premium_products.append(product)
        
print("All Products: ",products)
print("=" * 50)
print("Premium Products: ",premium_products)
print("=" * 50)

# Assume In Real World You Have 50k Product Records 
# Requirement: Find the Premium Products i.e product with price above 25000
# Implementing Solution Using Higher Order Functions i.e Declarative Style (What To Do)

# https://miro.medium.com/v2/resize:fit:1200/1*Jf5GJS1XtRsHWbZldcvOiQ.png
# With filter() - Declarative Approach - How To Do 

# filter(function, iterable)
# print(list(filter((lambda num:num%2 == 0), [1,2,3,4,5,6,7,8,9,10]))) # one line function 
print(list(filter((lambda product:product['price'] > 25000), products))) # one line function 
print("=" * 50)

premium_products = list(filter((lambda product:product['price'] > 25000), products))
for product in premium_products:
    print(product['name'], product['price'])
