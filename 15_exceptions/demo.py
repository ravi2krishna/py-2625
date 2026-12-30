# Exception Handling 

# When No Errors --> Nothing To Handle 
print("Program Execution Started")

num1 = 10 
num2 = 5

print("Result: ",num1/num2)

print("Program Execution Completed")

print("=" * 50)

# When We Have Errors -> "STOPS" the program execution
print("Program Execution Started")

num1 = 10 
num2 = "five"

# print("Result: ",num1/num2) # TypeError: unsupported operand type(s) for /: 'int' and 'str'

print("Program Execution Completed")

print("=" * 50)

# When We Have Errors -> Now We Want To Handle Errors
print("Program Execution Started")

num1 = 10 
num2 = "five"

try:
    print("Result: ",num1/num2) # TypeError: unsupported operand type(s) for /: 'int' and 'str'
except:
    print("WARNING!!!! Don't Divide Numbers With Strings!!!")
print("Program Execution Completed")

print("=" * 50)

# else in exception handling
print("Program Execution Started")

num1 = 10 
num2 = 5

try:
    print("Result: ",num1/num2) # TypeError: unsupported operand type(s) for /: 'int' and 'str'
except:
    print("WARNING!!!! Don't Divide Numbers With Strings!!!")
else:
    print("Calculation Done Successfully")
    
print("Program Execution Completed")

print("=" * 50)

# else in exception handling
print("Program Execution Started")

num1 = 10 
num2 = "five"

try:
    print("Result: ",num1/num2) # TypeError: unsupported operand type(s) for /: 'int' and 'str'
except:
    print("WARNING!!!! Don't Divide Numbers With Strings!!!")
else:
    print("Calculation Done Successfully")
    
print("Program Execution Completed")

print("=" * 50)

# finally: always run this code regardless exceptions 
print("Program Execution Started")

num1 = 10 
num2 = "five"

try:
    print("Result: ",num1/num2) # TypeError: unsupported operand type(s) for /: 'int' and 'str'
except:
    print("WARNING!!!! Don't Divide Numbers With Strings!!!")
else:
    print("Calculation Done Successfully")
finally:
    print("Closing Database Connection!!!!")
    
print("Program Execution Completed")

print("=" * 50)

# finally: always run this code regardless exceptions 
print("Program Execution Started")

num1 = 10 
num2 = 5

try:
    print("Result: ",num1/num2) # TypeError: unsupported operand type(s) for /: 'int' and 'str'
except:
    print("WARNING!!!! Don't Divide Numbers With Strings!!!")
else:
    print("Calculation Done Successfully")
finally:
    print("Closing Database Connection!!!!")
    
print("Program Execution Completed")

print("=" * 50)

# user-defined exceptions
age = int(input("Enter Your Age: "))

if age < 18:
    print("You Cannot Vote")
else:
    print("You Can Vote")


# user-defined exceptions

class UnderAgeError(Exception):
    pass 

age = int(input("Enter Your Age: "))

if age < 18:
    # raise TypeError("unsupported ")
    raise UnderAgeError("Below 18 Cannot Vote")
else:
    print("You Can Vote")
    
# multiple exceptions 
# data = [1,'two',0,4]
# # data = [1,0,4]
# for num in data:
#         print(1/num) # 1/1 - 1/two - 1/0 - 1/4  
#         # TypeError: unsupported operand type(s) for /: 'int' and 'str'
#         # ZeroDivisionError: division by zero

data = [1,'two',0,4]
# data = [1,0,4]

for num in data:
    try:
        print(1/data[10])
        print(1/num) # 1/1 - 1/two - 1/0 - 1/4  
        
    except TypeError:
        print("WARNING!!!!! Don't Divide Number With String")
    except ZeroDivisionError:
        print("WARNING!!!!! Don't Divide Number With Zero")
    except IndexError:
        print("WARNING!!!!! Don't Go Beyond Range")
    