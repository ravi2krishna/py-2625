# Set Operations 

# add(): Add Element To Set 
data = {10,20,30,40,50}
print(data)
data.add(60)
print(data)

# update(): Add Multiple Elements To Set 
data = {10,20,30,40,50}
print(data)
data.update([60,60,70,80])
print(data)

# pop(): Remove Element 
data = {10,20,30,40,50}
print(data)
data.pop()
print(data)

# remove(): Remove By value
data = {10,20,30,40,50}
print(data)
data.remove(10)
# data.remove(100)
print(data)

# discard(): Remove By value
data = {10,20,30,40,50}
print(data)
data.discard(10)
data.discard(100)
print(data)

# clear(): Empties Set
data = {10,20,30,40,50}
print(data)
data.clear()
print(data)

# copy(): Makes Copy 
data = {10,20,30,40,50}
print(data)
backup = data.copy()
print(backup)

# Sets Specific Methods 
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}

# union(): Combines Sets 
print(s1.union(s2))

# intersection: Get Common Elements 
print(s1.intersection(s2))

print(s1)
print(s2)

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
print(s1.intersection_update(s2))

print(s1)
print(s2)

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
print(s2.intersection_update(s1))

print(s1)
print(s2)

# difference(): Removes Common elements from the set and gives unique elements 

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
print(s1.difference(s2))
print(s2.difference(s1))

print(s1)
print(s2)

# difference_update(): Removes Common elements from the set and gives unique elements, Updates Calling Set 

s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
print(s1.difference_update(s2))

print(s1)
print(s2)

# symmetric_difference(): Removes Common elements from the set and takes combined elements from both sets
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
print(s1.symmetric_difference(s2))

print(s1)
print(s2)

# symmetric_difference_update(): Removes Common elements from the set and takes combined elements from both sets, Updates CallinG Set
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
print(s1.symmetric_difference_update(s2))

print(s1)
print(s2)

# issubset(): Checks if given set is a subset of another set 
s1 = {10,20,30,40,50}
s2 = {60,70,80}
s3 = {40,50}
print(s2.issubset(s1))
print(s3.issubset(s1))

# issuperset(): Checks if given set is a superset of another set 
print(s1.issuperset(s3))
print(s1.issuperset(s2))

# isdisjoint(): Check if sets have no common elements 
print(s1.isdisjoint(s2))
print(s1.isdisjoint(s3))