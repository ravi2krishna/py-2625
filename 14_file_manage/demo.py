# File Management With Python

# Syntax - 1 

file = open("14_file_manage/file.txt","r")
print(file)
print(file.read())
print(file.closed) # False -> Still Open 
file.close()
print(file.closed) # True -> File Closed

# Syntax - 2 (Recommended)
with open("14_file_manage/file.txt","r") as file_data:
    print(file_data)
    print(file_data.read())
print(file.closed) # True -> File Closed


# Create File 
with open("14_file_manage/write.txt","w") as file_data:
    print("File Created")
    
# Create File & Update Content
with open("14_file_manage/write.txt","w") as file_data:
    file_data.write("This content was updated to file using python")

# Delete File  
import os

file_path = "14_file_manage/write.txt"

if os.path.exists(file_path):
    os.remove(file_path)
else:
    print("File does not exist.")