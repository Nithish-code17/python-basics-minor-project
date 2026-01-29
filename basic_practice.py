# basics_practice.py

# ✅ Loops
print("----- Loop Example -----")
for i in range(1, 6):
    print("Number:", i)

# ✅ Functions
def greet(name):
    return f"Hello {name}! Welcome to Python."

print("\n----- Function Example -----")
print(greet("Sarwin"))

# ✅ Lists
numbers = [10, 20, 30, 40]
print("\n----- List Example -----")
print("Original:", numbers)
numbers.append(50)
print("After append:", numbers)

# ✅ Dictionaries
student = {
    "name": "Sarwin",
    "age": 20,
    "internship": "Dyizan Academic Internship"
}

print("\n----- Dictionary Example -----")
print(student)
print("Student Name:", student["name"])
