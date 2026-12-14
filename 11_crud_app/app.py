# Student Management System

# System Info -> Data should be READ ONLY
SYSTEM_INFO = ("Digital Tech","Student Management System","v1")

# Admin Info -> Data should be READ ONLY
ADMIN_INFO = ("9999999999","admin@digital.com")

# When Application Starts, Display System Info 
print("=" * 50)
print(f"     Welcome To {SYSTEM_INFO[0]}")
print(f"     {SYSTEM_INFO[1]}")
print(f"     Application Version {SYSTEM_INFO[-1]}")
print("=" * 50)

# Core Functionalities (CRUD)
# Add Student -> ID, Name, Scores, Skills
# Represent Students In Dictionary 
# students = {
#     "101": {
#         "name": "Ravi",
#         "scores": [90,80,90],
#         "skills": {"python","ai","sql"}
#     },
#     "102": {
#             "name": "John",
#             "scores": [90,80],
#             "skills": {"java","sql"}
#     }
# }

# Represent All Students Data In Below Dictionary
students = {}

# Build Menu Based System For CRUD Operations, Once You Learn Frontend Replace With Buttons 

while True:
    print("Choose An Option: ") # Assume These Are Buttons 
    print("1 - Create Student")
    print("2 - Update Student")
    print("3 - Delete Student")
    print("4 - Read Student")
    print("5 - Exit Application")

    choice = input("Enter Your Choice (1-5): ")
    
    if choice == "1":
        # Create Student 
        print("=" * 30)
        print("     Adding Student")
        print("=" * 30)
        
        # Prompt for Student ID
        student_id = input("Enter ID: ")
        
        if student_id in students:
            print("=" * 50)
            print(f"OOPS!!!!! Student ID {student_id} Already Exists In System")
            print("=" * 50)
            
        else:
            name = input("Enter Name: ").title()
            # name = name.title()
            
            scores = [] # 90, 80
            
            while True:
                score_input = input("Enter Score Or Type done: ") # 90, 80, done 
                
                if score_input == "done":
                    break 
                else:
                    scores.append(score_input)
                    
            skills = set() # ai, python 
            
            while True:
                skill_input = input("Enter Skill Or Type done: ") # ai, python, done 
                
                if skill_input == "done":
                    break 
                else:
                    skills.add(skill_input)
                
                
        
    elif choice == "2":
        # Update Student 
        print("=" * 30)
        print("     Updating Student")
        print("=" * 30)   
         
    elif choice == "3":
        # Delete Student 
        print("=" * 30)
        print("     Deleting Student")
        print("=" * 30)   
    
    elif choice == "4":
        # Read Student 
        print("=" * 30)
        print("     Reading Student")
        print("=" * 30)   

    elif choice == "5":
        # Exit Application 
        print("=" * 30)
        print("     Exiting Application")
        print("=" * 30) 
        break
        
    else:
        # Invalid Choice 
        print("=" * 50)
        print(f" Invalid Choice {choice}, Select Only (1-5)")
        print("=" * 50) 
    
