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
    
print("============================")


# For Loop 
prices_products = [1000,1500,2000,2500,3000,3500,4000,4500,5000]
# Requirement: Some Offer is running -> Provide a discount of 250 on each product 
# In Lists We Have Index, Which Start From Zero and Keeps Incrementing
# without for loop
print("============= Prices Before Discount =============")
# print(prices_products[index_number])
print(prices_products[0])
print(prices_products[1])
print(prices_products[2])
# print(prices_products[3])
# .
# .

print("============= Prices After Discount =============")
# print(prices_products[index_number])
print(prices_products[0]- 250)
print(prices_products[1] - 250)
print(prices_products[2] - 250)
# . - 250
# .
# .

# Requirement: Some Offer is running -> Provide a discount of 250 on each product
# We Have 10k Products 
prices_products = [1000,1500,2000,2500,3000,3500,4000,4500,5000,100000]

for price in prices_products:
    print("Price Of Product Before Discount: ",price)
    
for price in prices_products:
    print("Price Of Product After Discount: ",price - 250)
    
print("============================")

for num in range(1,11,1):
    print(num)

# Requirement: Generate 5k Employee ID's Starting From 10001 - 15000
for emp_id in range(10001,15001,1):
    print("Employee ID Generated: ",emp_id)
    
# I Need Multiples Of 5 i.e from 5 to 50
for num in range(5,50,5):
    print(num)
    
# prices_products = [1000,1500,2000,2500,3000,3500,4000,4500,5000,5500,6000,6500,7000,7500,100000]
for price in range(1000,100500,500):
    print("Price Of Product Before Discount: ",price)
