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
                
                if score_input.isdigit():
                    score_input = int(score_input)
                    if 0 <= score_input <= 100:
                        scores.append(score_input)
                    else:
                        print(f"Invalid Score {score_input}, Score Should Be (0-100) Only")
                else:
                    print(f"Invalid Score {score_input}, Only Digits Allowed")
                    
            skills = set() # ai, python 
            
            while True:
                skill_input = input("Enter Skill Or Type done: ") # ai, python, done 
                
                if skill_input == "done":
                    break 
                else:
                    skills.add(skill_input)
            
            print(students) # Before Adding 
            
            students[student_id] = {
                "name": name,
                "scores": scores,
                "skills": skills
            }
            
            print("============ Student Added ============")
            
            print(students) # After Adding 
                
        
    elif choice == "2":
        # Update Student 
        print("=" * 30)
        print("     Updating Student")
        print("=" * 30) 
        
        student_id = input("Enter ID To Update: ")
                
        if student_id in students:
            new_name = input("Enter New Name: ").title()
            students[student_id]["name"] = new_name
            print("=" * 30)
            print(f"Student ID {student_id} Updated")
            print("=" * 30)
        else:
            print("=" * 30)
            print(f"Student ID {student_id} Doesn't Exist")
            print("=" * 30)
        
        print(students) # After Updating      
          
         
    elif choice == "3":
        # Delete Student 
        print("=" * 30)
        print("     Deleting Student")
        print("=" * 30)   
        
        student_id = input("Enter ID To Delete: ")
                
        if student_id in students:
            students.pop(student_id)
            print("=" * 30)
            print(f"Student ID {student_id} Deleted")
            print("=" * 30)
        else:
            print("=" * 30)
            print(f"Student ID {student_id} Doesn't Exist")
            print("=" * 30)
        
        print(students) # After Deleting  

    
    elif choice == "4":
        # Read Student 
        print("=" * 30)
        print("     Reading Student")
        print("=" * 30)  

        student_id = input("Enter ID To Read: ")
                
        if student_id in students:
            # {'101': {'name': 'Ravi', 'scores': [90, 70, 80], 'skills': {'sql', 'python', 'ai'}}}
            data = students[student_id]
            # data = {'name': 'Ravi', 'scores': [90, 70, 80], 'skills': {'sql', 'python', 'ai'}}}
            name = data['name'] 
            scores = data['scores']
            
            # Average Score 
            total_score = 0
            count_scores = 0
            for score in scores:
                total_score += score
                count_scores += 1 
            
            average_score = total_score / count_scores
            
            # Highest Score - [90, 70, 80] - 90
            high_score = scores[0]
            
            for score in scores:
                if score > high_score:
                    high_score = score
            
            # Lowest Score - [90, 70, 80] - 70
            low_score = scores[0] 
            
            for score in scores:
                if score < low_score:
                    low_score = score 
                    
            # All Skills
            skills = data['skills']
            
            # Skills Count 
            skills_count = 0
            for skill in skills:
                skills_count += 1 
                
            # Displaying Students Information 
            print("=" * 30)
            print(f"Student Information")
            print("=" * 30)
            
            print(f"Student ID: {student_id}")
            print(f"Student Name: {name}")
            print(f"All Scores: {scores}")
            print(f"Average Score: {average_score}")
            print(f"High Score: {high_score}")
            print(f"Low Score: {low_score}")
            print(f"All Skills: {skills}")
            print(f"Skills Count: {skills_count}")
            
        else:
            print("=" * 30)
            print(f"Student ID {student_id} Doesn't Exist")
            print("=" * 30)
   

    elif choice == "5":
        # Exit Application 
        print("=" * 30)
        print("     Exiting Application")
        print("=" * 30) 
        
        # Display Admin Info 
        print("=" * 50)
        print(f"     Admin Contact Number {ADMIN_INFO[0]}")
        print(f"     Admin Email Address {ADMIN_INFO[-1]}")
        print("=" * 50)
        break
        
    else:
        # Invalid Choice 
        print("=" * 50)
        print(f" Invalid Choice {choice}, Select Only (1-5)")
        print("=" * 50) 
    
