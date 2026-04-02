# =========================================
# 📘 Week 1 — Python Foundations Practice
# =========================================

# -------------------------------
# 1. CONTROL FLOW
# -------------------------------

print("=== Control Flow ===")

# 1.1 Conditional Statements
print("\n--- Conditional Statements ---")

age = 20

if age < 18:
    print("You are a minor")
elif age == 18:
    print("You just became an adult")
else:
    print("You are an adult")


# 1.2 Loops
print("\n--- For Loop ---")

# for loop (fixed iterations)
for i in range(5):
    print("For loop iteration:", i)

print("\n--- While Loop ---")

# while loop (condition-based)
count = 0
while count < 3:
    print("While loop count:", count)
    count += 1


# 1.3 Loop Control Statements
print("\n--- Loop Control: break ---")

for i in range(5):
    if i == 3:
        break
    print(i)

print("\n--- Loop Control: continue ---")

for i in range(5):
    if i == 2:
        continue
    print(i)

print("\n--- Loop Control: pass ---")

for i in range(3):
    pass  # placeholder (no action)
print("Pass executed (no output inside loop)")


# -------------------------------
# 2. DATA STRUCTURES
# -------------------------------

print("\n=== Data Structures ===")

# 2.1 List
print("\n--- List ---")

fruits = ["apple", "banana", "apple"]
print("Original list:", fruits)

fruits.append("orange")  # mutable
print("After adding:", fruits)


# 2.2 Tuple
print("\n--- Tuple ---")

numbers = (1, 2, 3)
print("Tuple:", numbers)

# numbers[0] = 10  # ❌ Error (immutable)


# 2.3 Set
print("\n--- Set ---")

unique_numbers = {1, 2, 2, 3, 4}
print("Set (duplicates removed):", unique_numbers)


# 2.4 Dictionary
print("\n--- Dictionary ---")

student = {
    "name": "Ali",
    "age": 20
}

print("Student Name:", student["name"])
print("Student Age:", student["age"])

# Modify dictionary
student["age"] = 21
print("Updated Age:", student["age"])


# -------------------------------
# 🔑 SUMMARY OUTPUT
# -------------------------------

print("\n=== Summary ===")
print("Control Flow → decision making + loops")
print("Loops → repeat tasks")
print("Loop Control → control loop behavior")
print("Data Structures → store and manage data")