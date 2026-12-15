#Task Three

import csv

with open("../csv/employees.csv", mode="r", newline="") as file:
    reader = csv.reader(file)
    employees_data = [row for row in reader]


full_names = [f"{row[0]} {row[1]}" for row in employees_data[1:]]
print("All employee names:")
print(full_names)

# Filter names that contain the letter 'e'
names_with_e = [name for name in full_names if "e" in name.lower()]
print("\nEmployee names containing 'e':")
print(names_with_e)