# Nested Conditionals 

# Here inner condition is only checked if the outer condition is true. 

if True:
    print("Hello")
    
if True: # This is not nested condition
    print("How Are You") 
    
# Nested Condition
if True: # Outer Condition
    print("Hello")
    if True: # Inner Condition 
        print("How Are You") 
        
if False: # Outer Condition 
    # Code is not analyzed because condition is statically evaluated as false
    print("Hello")
    if True: # Inner Condition 
        print("How Are You") 
        
# Voting Application 
full_name = input("Enter Your Full Name: ")
age = int(input("Enter Your Age: "))
if age >= 18:
    has_id = input("Do You Have ID (yes/no): ")
    if has_id == "yes":
        print(f"{full_name} Can Vote")
    else:
        print(f"{full_name} You Cannot Vote Without ID Proof")
else:
    print(f"{full_name} You Cannot Vote, You Are Just {age}")
    
print("========================")

# Real Time Use Cases 
# Net Banking: First Will Check Credentials, if Credentials are valid, then Only Check OTP