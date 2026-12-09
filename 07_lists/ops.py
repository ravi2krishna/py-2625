# List Operations 

# append(): Add To End Of List 
data = [10,20,30,40,50]
print(data)
data.append(60)
print(data)

# employee_records = []
# employee = input("Enter Employee To Add: ")
# employee_records.append(employee)
# print(employee_records)

# extend(): Add Iterables To List 
data = [10,20,30,40,50]
print(data)
data.extend([60,70,80]) # TypeError: 'int' object is not iterable
print(data)

# insert(): Add Element At Specific Position
data = [10,20,40,50]
print(data)
# data.append(30)
data.insert(2,30)
print(data)

# pop(): Removes Last Element 
data = [10,20,30,40,50]
print(data)
data.pop()
print(data)

data = [10,20,30,40,50]
print(data)
data.pop(0) # remove based on index 
print(data)

# remove(): Remove By Value 
data = [10,20,30,40,50]
print(data)
data.remove(30)
print(data)

# clear(): Remove All Data and Empties 
data = [10,20,30,40,50]
print(data)
data.clear()
print(data)

# index(): Used To get index position of value 
data = [10,20,30,40,50]
print(data)
index = data.index(30)
print(index)
print(data.index(20))

# count(): Count The Occurrences 
data = [10,10,10,20]
data.count(10)
print(data.count(10))

# reverse(): Reverse List 
data = [10,20,30,40,50]
print(data)
data.reverse()
print(data)

# sort(): Sorts List, default order is Ascending 
data = [10,20,40,30,50]
print(data)
data.sort()
print(data)

data = [10,20,40,30,50]
print(data)
data.sort(reverse=True) # Sort By Descending Order
print(data)

# copy(): Creates Copy Of List 
data = [10,20,30,40,50]
print(data)
backup = data.copy()
print(backup)

# Requirement, Store Multiple Employee PAN ID's 
pan_ids = ["ABCDE1234A","ABCDE1234B","ABCDE1234C","ABCDE1234D"]
print(pan_ids)

pan_ids[0] = "ABCDE1234Z"
print(pan_ids)

pan_ids = ["ABCDE1234A","ABCDE1234B","ABCDE1234B","ABCDE1234B"]
print(pan_ids)

