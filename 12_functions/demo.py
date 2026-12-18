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