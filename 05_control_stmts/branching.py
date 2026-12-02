# Branching Structures (Jump Statements)

for num in range(1,11,1):
    print(num)
    
print("=================")

# break: Allows You To Exit The Loops Early 
for num in range(1,11,1):
    # Stop the Loop, When Number Becomes 5
    if num == 5: # 20k employees, find emp_id, found at 12500, stop here  
        break 
    print(num)

print("=================")

# continue: Allows You To Skip The Iteration In Loop 
for num in range(1,11,1):
    # Skip The 5th Iteration
    if num == 5: # 20k employees, skip bonus for emp_id, found at 12500, skip this employee  
        continue   
    print(num)

print("=================")

# pass: acts as a place holder, does nothing  
# Requirement: To Perform Some Operations In The Future 
# When Salary Is Above 25000, We Want To Do Something For Employee In The Future
emp_salary = 10000
if emp_salary > 25000:
    # We Want To Do Something In The Future
    pass # Park ___________
    
# Others Operations To Work On 
print("Working With Next Functionalities")

# After 6 Months In Future
# When Salary Is Above 25000, We Want To Do Something For Employee In The Future
# Something Is Promote To Permanent Employee

emp_salary = 35000
if emp_salary > 25000:
    print("Employee Status Permanent")
    
# When Working With OOP 
class Student:
    student_id = 101
    student_name = "Ravi"
    student_email = "ravi@gmail.com"
    student_contact = 99009090900
    student_gpa = 9.3
    student_enrolled_courses = ["python","sql","ai"]
    
# Park Trainer 
class Trainer:
    pass 

# Park Mentor 
class Mentor:
    pass 

class Admin:
    admin_id = 101
    admin_name = "Ravi"
    admin_email = "ravi@gmail.com"
   