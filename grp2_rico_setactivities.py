# Set Activities

# Activity 1: Remove Duplicates
numbers = [1, 2, 2, 3, 4, 4, 5]

# convert to set and print unique values
unique_numbers = set(numbers)
print(unique_numbers)


# Activity 2: Add and Remove
fruits = {"apple", "banana"}

# add "orange"
fruits.add("orange")

# remove "banana"
fruits.remove("banana")

print(fruits)


# Activity 3: Set Operations
A = {1, 2, 3}
B = {3, 4, 5}

# union
print(A.union(B))

# intersection
print(A.intersection(B))


# Activity 4 (Challenge): Common Students

classA = {"John", "Ana", "Mark"}
classB = {"Ana", "Mark", "Liza"}

# students in BOTH classes
print(classA.intersection(classB))

# ALL students
print(classA.union(classB))
You sent
