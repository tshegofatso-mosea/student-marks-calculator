# Student Marks Calculator - by Tshego

name = input("Enter student name: ")
mark1 = float(input("Enter mark 1: "))
mark2 = float(input("Enter mark 2: "))
mark3 = float(input("Enter mark 3: "))

average = (mark1 + mark2 + mark3) / 3

print("\n--- Result ---")
print(f"Student: {name}")
print(f"Average: {average:.2f}")

if average >= 50:
    print("Result: PASS")
else:
    print("Result: FAIL")

with open("results.txt", "a") as file:
    file.write(f"{name} - Average: {average:.2f}\n")

print("Saved to results.txt")
