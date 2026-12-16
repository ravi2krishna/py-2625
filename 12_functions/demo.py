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