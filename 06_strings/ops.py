# String Operations / Methods

greet = "hi"
print(greet)

print("=" * 50)
result = greet.capitalize() # Manipulate 
# capitalize(): Return a capitalized version of the string.
print(greet) # Original String Not Modified as strings are immutable

print(result)

# Simulate Gmail Functionality - Transformation
#   RAvi2kRiSHnA   -> ravi2krishna@gmail.com 

email = input("Enter Email ID: ")
print("Original Email Given: "+email)

# lower(): Return a copy of the string converted to lowercase. 
transformed_email = email.lower()
print("Transformed Email: "+transformed_email)

# strip(): for left and right side remove spaces
# lstrip(): for only the left side remove spaces
# rstrip(): for only the right side remove spaces

transformed_email = transformed_email.strip()
print("Transformed Email: "+transformed_email)

# add email domain use concatenation
domain = "@gmail.com"
transformed_email = transformed_email + domain
print("Final Transformed Email: "+transformed_email)

print("=" * 50)

# Simulate PAN Card Functionality - Validation 
pan = input("Enter PAN ID: ")
print("Original PAN: "+pan) # @anopk1219e --> anopk1219e -> an12 

# isalnum() method to check if a Python string contains only alphabets and numbers
valid_pan = pan.isalnum()
print(f"Given PAN {pan} is {valid_pan}")

valid_pan = pan.isalnum() and len(pan) == 10 # abcde12345
print(f"Given PAN {pan} is {valid_pan}")

# anopk1219e -> first five should be alphabet, next four should be numeric and last is alphabet
first_five = pan[0:5:1]
print(first_five)
middle_four = pan[5:9]
print(middle_four)
last_one = pan[-1]
print(last_one)

if len(pan) == 10 and first_five.isalpha() and middle_four.isdigit() and last_one.isalpha():
    print(f"Given PAN {pan} is {valid_pan}")
    transformed_pan = pan.upper()
    print(f"Transformed PAN is {transformed_pan}")
else:
    print(f"Given PAN {pan} is Invalid")
    
# Validate - Aadhar - GST Number - Passport Number 