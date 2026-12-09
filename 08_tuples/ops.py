# Tuple Operations 

# index(): Used To get index position of value 
data = (10,20,30,40,50)
print(data)
index = data.index(30)
print(index)
print(data.index(20))

# count(): Count The Occurrences 
data = (10,10,10,20)
data.count(10)
print(data.count(10))

# List Vs Tuple
data = [10,20,30,40,50]
print(data)
data[0] = 100
print(data)

data = (10,20,30,40,50)
print(data) 
# data[0] = 100 # TypeError: 'tuple' object does not support item assignment
print(data)

data = list()

data = tuple()

# Requirement, Store Multiple Employee PAN ID's 
pan_ids = ["ABCDE1234A","ABCDE1234B","ABCDE1234C","ABCDE1234D"]
print(pan_ids) # Before

pan_ids[0] = "ABCDE1234Z"
print(pan_ids) # After

print("=" * 50)

# Requirement, Store Multiple Employee PAN ID's 
pan_ids = tuple(["ABCDE1234A","ABCDE1234B","ABCDE1234C","ABCDE1234D"])
print(pan_ids)

pan_ids[0] = "ABCDE1234Z"
print(pan_ids)