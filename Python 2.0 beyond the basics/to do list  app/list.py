# A list of favorite fruits
fruits = ["apple", "banana", "cherry"]

print("Original list of fruits:", fruits)

# 1. Accessing items
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])

# 2. Adding a new fruit
fruits.append("mango")
print("After adding mango:", fruits)

# 3. Inserting a fruit at a specific position
fruits.insert(1, "orange")
print("After inserting orange at position 1:", fruits)

# 4. Removing a fruit
fruits.remove("banana")
print("After removing banana:", fruits)

# 5. Changing an item
fruits[0] = "grapes"
print("After changing first fruit to grapes:", fruits)

# 6. Looping through the list
print("All fruits one by one:")
for fruit in fruits:
    print(fruit)

# 7. Length of the list
print("Number of fruits in the list:", len(fruits))

#8.checking item in list
if "cherry" in fruits:
    print("yes it's there")
else:
    print("it's not there.")
    