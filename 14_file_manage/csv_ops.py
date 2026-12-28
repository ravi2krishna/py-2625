# Working With CSV Files / Data 

with open("14_file_manage/students.csv","r") as file_data:
    print(file_data.read())

print("=" * 50)

# Customer Requirement: Fetch Me All Students From Hyderabad 
import csv 

with open("14_file_manage/students.csv","r") as file_data:
    print("Students From Hyderabad")
    csv_reader = csv.reader(file_data)
    for row in csv_reader:
        # print(row)
        # print(row[-1])
        if row[-1] == "Hyderabad":
            print(row)
            
print("=" * 50)

with open("14_file_manage/emp.csv","w") as file_data:
    print("Create Employees File")
    csv_writer = csv.writer(file_data)
    csv_writer.writerow(['first_name','last_name','email'])
    csv_writer.writerow(['john','doe','john_doe@gmail.com'])
    csv_writer.writerow(['mike','lawn','mike@gmail.com'])

print("=" * 50)
    