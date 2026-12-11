# Dictionaries Operations / Methods 

data = {"a":"apple","b":"banana"}
print(type(data))
print(data)

# update(): Adds/Updates To Dictionary
data.update({"c":"cherry"}) # If Key is Not Present, Then Adds 
print(data)

data.update({"a":"apricot"}) # If Key is Present, Then Updates 
print(data)

# pop(): Remove By Key
data = {"a":"apple","b":"banana"}
print(data)
data.pop("a")
print(data)

# popitem(): Remove Last Item
data = {"a":"apple","b":"banana"}
print(data)
data.popitem()
print(data)

# clear(): Empties Dictionary
data = {"a":"apple","b":"banana"}
print(data)
data.clear()
print(data)

# get(): Used To Get Value Based On key 
data = {"a":"apple","b":"banana"}
print(data)
output = data.get("a")
print(output)
print(data.get("a"))

# keys(): Used To Keys 
data = {"a":"apple","b":"banana"}
print(data)
data.keys()
print(data.keys())

for key in data.keys():
    print(key)
    
# values(): Used To Get Values
data = {"a":"apple","b":"banana"}
print(data)
data.values()
print(data.values())

for value in data.values():
    print(value)
    
# items(): Used To get Keys & Values 
data = {"a":"apple","b":"banana"}
print(data)
data.items()
print(data.items())

for item in data.items():
    print(item)
    
# setdefault(): Returns Value Of key, if key is already present
# If Key Is Not There, Then Adds and Returns Value 
data = {"a":"apple","b":"banana"}
print(data)
print(data.setdefault("b","blueberry"))
print(data)

data = {"a":"apple","b":"banana"}
print(data)
print(data.setdefault("c","cherry"))
print(data)

# copy(): Makes A Copy
data = {"a":"apple","b":"banana"}
print(data)
backup = data.copy()
print(backup)