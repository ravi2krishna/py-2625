# Looping Structures (Iteration Statements) (Repetition)

# while loop 

while False: # Code is not analyzed because condition is statically evaluated as false
    print("Repeat...")
    print("Code.............")
    
# while True: # Always True -> Forms Infinite Loop
#     print("Repeat...")
#     print("Code.............")
    
# To Terminate Execution Use Control + c 

# Counters 
count = 1
while count <= 5:
    print("Count Is: ",count)
    count += 1 

print("============================")

# Generate 5k Employee ID's
emp_id = 10000 
while emp_id <= 15000:
    print("Employee ID Generated: ",emp_id)
    emp_id += 1

print("============================")

# Requirement: You Found A Lost Phone, Your'e Trying To Unlock 
# Tell Me At Which Attempt, The Phone Will Be Unlocked ?? 

actual_pin = "2345"
user_given_pin = ""

while user_given_pin != actual_pin:
    user_given_pin = input("Enter PIN To Unlock: ")

print("Phone Unlocked")    
    