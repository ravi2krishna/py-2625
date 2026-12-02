#  Nested Loops 

# Generate Math Table 

# 1 X 1 - 1 X 2 - 1 X 3 - 1 X 4 - 1 X 5 - ........
# 2 X 1 - 2 X 2 - 2 X 3 - 2 X 4 - 2 X 5 - ........
# 3 X 1 - 3 X 2 - 3 X 3 - 3 X 4 - 3 X 5 - ........
# 4 X 1 - 4 X 2 - 4 X 3 - 4 X 4 - 4 X 5 - ........
# 5 X 1 - 5 X 2 - 5 X 3 - 5 X 4 - 5 X 5 - ........
# .....
# .....
# .....

for outer in range(1,6,1):
    print(outer)
    for inner in range(1,6,1):
        print(inner)
        
print("=====================")

for outer in range(1,6,1):
    print("Outer ",outer)
    for inner in range(1,6,1):
        print("Inner ",inner)

print("=====================")

for outer in range(1,6,1):
    for inner in range(1,6,1):
        print(f"{outer} X {inner} = {outer * inner}")

print("=====================")

# Real World Use Case For Nested Loops - Ecommerce Platforms
shoe_colors = ["white","black","red"]
shoe_sizes = ["uk-6","uk-7","uk-8","uk-9"]
print("Choose The Option: ")
for color in shoe_colors:
    for size in shoe_sizes:
        print(f"{color} ---- {size}")

print("=====================")
        
# Nested While 
outer = 1
while outer < 6:
    inner = 1
    while inner < 6:
        print(f"{outer} X {inner} = {outer * inner}")
        inner += 1
    outer += 1
        

