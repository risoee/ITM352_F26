import csv
import os
# Check if the file exisits and is readbale 
if not os.path.exists("window_cleaning_employees.csv"):
    print("Error: file window_cleaning_employees.csv does not exist.")
    exit(1)

if not os.access("window_cleaning_employees.csv", os.R_OK):
    print("Error: File is not readable.")
    exit(1)
else:
    file_size = os.path.getsize("window_cleaning_employees.csv")
    print(f"File exists and is readable. Size: {file_size} bytes.")

csv_filename = "window_cleaning_employees.csv"
salaries = []

# Read the CSV file and store the salaries in a list
with open(csv_filename, mode='r') as csv_file:
    reader = csv.reader(csv_file)
    headers = next(reader)  # Skip the header row
    print(f"Headers: {headers}") # print the headers for debugging 
    salary_index = headers.index("Annual_Salary")  # Find the index of the Annual_Salary column
    for row in reader:
        salary = float(row[salary_index])  # Convert salary to float
        salaries.append(salary)

# Compute salary stats 
avg_salary = sum(salaries) / len(salaries)
min_salary = min(salaries)
max_salary = max(salaries)

# Print the results
print(f"Average Salary: ${avg_salary:.2f}")
print(f"Minimum Salary: ${min_salary:.2f}")
print(f"Maximum Salary: ${max_salary:.2f}")
