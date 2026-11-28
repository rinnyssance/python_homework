
# ============================================================
# CODE THE DREAM - PYTHON 100
# ASSIGNMENT 4: INTRODUCTION TO DATA ENGINEERING
# TASK 1: CREATING AND MANIPULATING DATAFRAMES
# ============================================================

# Import the Pandas library.
# Pandas helps us organize, manipulate, and analyze tabular data.
#
# "pd" is a commonly used alias (short name) for Pandas.
# This allows us to write pd.DataFrame() instead of pandas.DataFrame().

import pandas as pd


# ============================================================
# TASK 1.1 - CREATE A DATAFRAME FROM A DICTIONARY
# ============================================================

# First, create a Python dictionary named "data".
#
# A dictionary stores information as key-value pairs.
#
# Here:
# - The keys ("Name", "Age", "City") become column names.
# - The lists contain the values for each column.
# - Each position in the lists represents one employee.
#
# IMPORTANT:
# The assignment tests expect these exact values.
# Do not change the names, ages, or cities.

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["New York", "Los Angeles", "Chicago"]
}

# Convert our dictionary into a Pandas DataFrame.
#
# A DataFrame is a table containing rows and columns,
# similar to a spreadsheet.
#
# pd.DataFrame(data) creates the table.
#
# We save it in "task1_data_frame" because the test expects
# this exact variable name.

task1_data_frame = pd.DataFrame(data)

# Print the DataFrame so we can see its contents.
# Pandas automatically adds an index starting at 0.

print("TASK 1.1 - Original DataFrame:")
print(task1_data_frame)


# ============================================================
# TASK 1.2 - ADD A NEW COLUMN
# ============================================================

# Make a copy of our original DataFrame.
#
# Why use .copy()?
# We want to preserve our original data and avoid changing
# it accidentally while experimenting.
#
# The copied DataFrame is independent of the original.

task1_with_salary = task1_data_frame.copy()

# Add a new column called "Salary".
#
# Using square brackets with a new column name creates
# that column if it does not already exist.
#
# Pandas assigns each salary to its corresponding row:
# Alice   -> 70000
# Bob     -> 80000
# Charlie -> 90000

task1_with_salary["Salary"] = [70000, 80000, 90000]

# Print the updated DataFrame.
# Notice the new Salary column.

print("\nTASK 1.2 - DataFrame with Salary:")
print(task1_with_salary)


# ============================================================
# TASK 1.3 - MODIFY AN EXISTING COLUMN
# ============================================================

# Create another copy, this time using the DataFrame
# that already contains the Salary column.
#
# This preserves both of our previous DataFrames.

task1_older = task1_with_salary.copy()

# Increase the Age column by 1.
#
# The expression on the RIGHT:
# task1_older["Age"] + 1
# adds 1 to every value in the Age column.
#
# The assignment on the LEFT:
# task1_older["Age"] =
# saves the results back into that column.
#
# This is a vectorized operation.
# We can modify an entire column without writing a for loop.
#
# Expected results:
# Alice:   25 -> 26
# Bob:     30 -> 31
# Charlie: 35 -> 36

task1_older["Age"] = task1_older["Age"] + 1

# Print the modified DataFrame.
# The ages should now be 26, 31, and 36.

print("\nTASK 1.3 - Employees One Year Older:")
print(task1_older)


# ============================================================
# TASK 1.4 - EXPORT DATAFRAME TO CSV
# ============================================================

# Export the updated DataFrame into a CSV file.
#
# CSV means Comma-Separated Values.
# It is a common file format used in data analysis.
#
# The .to_csv() method saves DataFrame contents to a file.
#
# "employees.csv" is the required filename.
#
# index=False is important!
# By default, Pandas includes row index numbers.
# Our assignment wants ONLY the actual DataFrame columns.
#
# Run the program from the assignment4 folder so that
# employees.csv is created there.

task1_older.to_csv("employees.csv", index=False)

# Display a confirmation message after saving.

print("\nTASK 1.4 - Saved employees.csv successfully!")

# ============================================================
# TASK 2.1 - READ DATA FROM A CSV FILE
# ============================================================

# In Task 1, we exported our employee data to employees.csv.
# Now we want to import that data back into Python.

# pd.read_csv() reads a CSV file and converts it
# into a Pandas DataFrame.

# Pandas automatically recognizes the column names
# from the first line of the CSV file.

# Store the imported data in a new variable.
# The unit tests require the name "task2_employees".

task2_employees = pd.read_csv("employees.csv")

# Print the imported DataFrame to verify its contents.

print("\nTASK 2.1 - Employees from CSV:")
print(task2_employees)

# ============================================================
# TASK 2.2 - READ DATA FROM A JSON FILE
# ============================================================

# JSON stands for JavaScript Object Notation.
# It is commonly used to transfer data between applications,
# databases, web services, and APIs.

# Our JSON file contains two employee objects.
# Each object represents one row in our new DataFrame.

# pd.read_json() reads the JSON file and converts
# its structured data into a Pandas DataFrame.

# The unit tests require the variable name "json_employees".

json_employees = pd.read_json("additional_employees.json")

# Print the DataFrame to verify that both employees
# were imported correctly.

print("\nTASK 2.2 - Employees from JSON:")
print(json_employees)

# ============================================================
# TASK 2.3 - COMBINE TWO DATAFRAMES
# ============================================================

# We currently have two separate DataFrames:
#
# task2_employees: 3 employees imported from CSV.
# json_employees:  2 employees imported from JSON.

# pd.concat() combines multiple DataFrames.

# The square brackets inside pd.concat() create a list
# containing the DataFrames that we want to combine.

# By default, pd.concat() stacks the rows vertically.
# This works because both DataFrames have matching columns.

# ignore_index=True tells Pandas to create a new index
# instead of keeping the original row numbers.

# Without ignore_index=True:
# Our index would be 0, 1, 2, 0, 1.

# With ignore_index=True:
# Our index becomes 0, 1, 2, 3, 4.

more_employees = pd.concat(
    [task2_employees, json_employees],
    ignore_index=True
)

# Print the combined DataFrame.
# We should now have five employees and four columns.

print("\nTASK 2.3 - Combined Employee DataFrame:")
print(more_employees)


# ============================================================
# TASK 3 - DATA INSPECTION WITH PANDAS
# ============================================================

# In this task, we are learning how to inspect a DataFrame.
#
# Data inspection helps us understand:
# 1. What information is in our dataset.
# 2. How many rows and columns we have.
# 3. What types of data we are working with.
# 4. Whether any values are missing.
#
# We will use the more_employees DataFrame from Task 2.
# It should contain five employees and four columns.


# ============================================================
# TASK 3.1 - VIEW THE FIRST THREE ROWS
# ============================================================

# The head() method displays rows from the beginning
# of a DataFrame.
#
# By default, head() returns the first five rows.
#
# Passing 3 inside the parentheses tells Pandas
# that we only want the first THREE rows.
#
# We must store the result in "first_three" because
# the instructor's test expects this exact variable name.

first_three = more_employees.head(3)

# Print the first three rows.
# Expected employees: Alice, Bob, and Charlie.

print("\nTASK 3.1 - First Three Employees:")
print(first_three)


# ============================================================
# TASK 3.2 - VIEW THE LAST TWO ROWS
# ============================================================

# The tail() method displays rows from the END
# of a DataFrame.
#
# Like head(), the default is five rows.
#
# Passing 2 tells Pandas to return only the
# last TWO rows.
#
# This is useful when checking the end of a dataset
# or verifying that new data was appended correctly.

last_two = more_employees.tail(2)

# Print the last two employees.
# Expected employees: Eve and Frank.
#
# Their original row indexes should remain 3 and 4.

print("\nTASK 3.2 - Last Two Employees:")
print(last_two)


# ============================================================
# TASK 3.3 - GET THE SHAPE OF THE DATAFRAME
# ============================================================

# The shape attribute tells us the dimensions
# of a DataFrame.
#
# It returns a tuple containing:
#
# (number_of_rows, number_of_columns)
#
# Our combined dataset contains:
# 5 employees = 5 rows
# 4 categories = 4 columns
#
# Therefore, the expected shape is (5, 4).
#
# IMPORTANT:
# shape is an ATTRIBUTE, not a method.
# Do not put parentheses after it.

employee_shape = more_employees.shape

# Print the dimensions of our DataFrame.

print("\nTASK 3.3 - DataFrame Shape:")
print(employee_shape)


# ============================================================
# TASK 3.4 - DISPLAY DATAFRAME INFORMATION
# ============================================================

# The info() method displays a summary of our dataset.
#
# It provides information about:
#
# - The DataFrame's index and total number of entries.
# - Each column's name.
# - How many non-null values each column contains.
# - Each column's data type (dtype).
# - Approximate memory usage.
#
# A non-null value is a value that is not missing.
#
# Common Pandas data types include:
#
# int64   -> Integer numbers, such as 25 or 70000.
# float64 -> Decimal numbers, such as 3.14.
# object  -> Often used for text, such as employee names.
# bool    -> Boolean values (True or False).
#
# Our employee dataset should have five non-null
# entries in every column because no data is missing.
#
# NOTE:
# The info() method prints the summary itself.
# We do not need to wrap it inside print().
#
# print(more_employees.info()) would also print None
# because info() returns None.

print("\nTASK 3.4 - DataFrame Information:")
more_employees.info()
# ============================================================
# TASK 4 - DATA CLEANING AND PREPROCESSING
# ============================================================

# Real-world datasets are not always clean.
# They may contain missing values, duplicate records,
# inconsistent formatting, and incorrect data types.
#
# Data cleaning prepares information for accurate analysis.


# ============================================================
# TASK 4.1 - IMPORT AND COPY DIRTY DATA
# ============================================================

# Read the dirty_data.csv file provided by the instructor.
# This creates a DataFrame containing the original data.

dirty_data = pd.read_csv("dirty_data.csv")

print("\nTASK 4.1 - Original Dirty Data:")
print(dirty_data)

# Create a separate copy of the original DataFrame.
#
# We want to preserve the original dataset so that we
# can compare it with our cleaned dataset later.
#
# Without copy(), changes made to clean_data could
# also affect dirty_data.

clean_data = dirty_data.copy()

# All remaining cleaning operations will be performed
# on clean_data, not dirty_data.

# ============================================================
# TASK 4.2 - REMOVE DUPLICATE ROWS
# ============================================================

# Duplicate rows can distort statistical calculations
# and cause certain observations to be counted twice.
#
# In this dataset, Bob appears twice with identical data.

# drop_duplicates() removes identical rows.
#
# inplace=True modifies clean_data directly instead
# of returning a new DataFrame.

clean_data.drop_duplicates(inplace=True)

print("\nTASK 4.2 - Duplicate Rows Removed:")
print(clean_data)

# len() returns the number of rows in the DataFrame.
# We should now have six employees instead of seven.

print("Remaining rows:", len(clean_data))

# ============================================================
# TASK 4.3 - CONVERT AGE TO NUMERIC
# ============================================================

# The Age column should contain numerical values.
#
# However, dirty datasets may contain strings,
# missing values, or other invalid information.

# pd.to_numeric() converts values into numeric data types.
#
# errors="coerce" tells Pandas to convert invalid
# numerical values into NaN instead of raising an error.
#
# NaN stands for Not a Number and is commonly used
# to represent missing numerical information.

clean_data["Age"] = pd.to_numeric(
    clean_data["Age"],
    errors="coerce"
)

print("\nTASK 4.3 - Age Converted to Numeric:")
print(clean_data)

# Count how many age values are missing.
#
# isna() identifies missing values.
# sum() counts how many values are missing.

print("Missing ages:", clean_data["Age"].isna().sum())

# We will fill the missing age in Task 4.5.

# ============================================================
# TASK 4.4 - CLEAN AND CONVERT SALARY
# ============================================================

# The Salary column contains invalid placeholders:
#
# "unknown"
# "n/a"
#
# These values cannot be used directly in mathematical
# calculations.

# First, remove extra whitespace from the salary values.
#
# astype("string") converts the values to Pandas strings
# while preserving missing values.
#
# str.strip() removes spaces from the beginning
# and end of each string.

clean_data["Salary"] = (
    clean_data["Salary"].astype("string").str.strip()
)

# Replace known invalid placeholders with pd.NA.
#
# pd.NA represents missing data in Pandas.

clean_data["Salary"] = clean_data["Salary"].replace(
    ["unknown", "n/a"],
    pd.NA
)

# Convert the remaining salary values into numbers.
#
# Any other invalid numerical values will become
# missing values because of errors="coerce".

clean_data["Salary"] = pd.to_numeric(
    clean_data["Salary"],
    errors="coerce"
)

print("\nTASK 4.4 - Salary Converted to Numeric:")
print(clean_data)

# Count the missing salary values.

print("Missing salaries:", clean_data["Salary"].isna().sum())

# ============================================================
# TASK 4.5 - FILL MISSING NUMERICAL VALUES
# ============================================================

# Replacing missing values with estimated values
# is called imputation.
#
# We will use two statistical measures:
#
# Mean: The arithmetic average of a dataset.
# Median: The middle value of an ordered dataset.
#
# Pandas mean() and median() ignore missing values
# by default.


# ------------------------------------------------------------
# FILL MISSING AGE VALUES WITH THE MEAN
# ------------------------------------------------------------

# Calculate the average of the known ages.

mean_age = clean_data["Age"].mean()

# Expected mean age: 31.6

print("\nMean age:", mean_age)

# fillna() replaces missing values with a specified value.
#
# Convert the Age column to float first so that
# it can store decimal values such as 31.6.

clean_data["Age"] = (
    clean_data["Age"].astype(float).fillna(mean_age)
)


# ------------------------------------------------------------
# FILL MISSING SALARY VALUES WITH THE MEDIAN
# ------------------------------------------------------------

# Calculate the median of the known salaries.

median_salary = clean_data["Salary"].median()

# Expected median salary: 67500

print("Median salary:", median_salary)

# Convert Salary to float to support a median that
# could potentially contain decimal values.
#
# Replace missing salaries with the median.

clean_data["Salary"] = (
    clean_data["Salary"].astype(float).fillna(median_salary)
)

print("\nTASK 4.5 - Missing Numeric Values Filled:")
print(clean_data)

# Verify that no missing age or salary values remain.

print("Remaining missing ages:",
      clean_data["Age"].isna().sum())

print("Remaining missing salaries:",
      clean_data["Salary"].isna().sum())
# ============================================================
# TASK 4.6 - STANDARDIZE DATE FORMATS
# ============================================================

# The Hire Date column contains several date formats.
#
# Examples:
# 2021/01/15
# 2020-03-18
# 3/25/2019
#
# Dates stored as strings are difficult to use
# for chronological calculations.

# Remove any extra whitespace surrounding the dates.

clean_data["Hire Date"] = clean_data["Hire Date"].str.strip()

# pd.to_datetime() converts strings into datetime values.
#
# format="mixed" allows Pandas to interpret different
# date formats within the same column.
#
# errors="coerce" converts invalid dates into NaT.
#
# NaT stands for Not a Time and represents
# missing or invalid datetime values.

clean_data["Hire Date"] = pd.to_datetime(
    clean_data["Hire Date"],
    format="mixed",
    errors="coerce"
)

print("\nTASK 4.6 - Standardized Hire Dates:")
print(clean_data)

# Check the data type of the Hire Date column.

print("Hire Date data type:", clean_data["Hire Date"].dtype)

# Verify that no dates were lost during conversion.

print("Missing hire dates:",
      clean_data["Hire Date"].isna().sum())
# ============================================================
# TASK 4.7 - STANDARDIZE TEXT VALUES
# ============================================================

# Inconsistent capitalization and whitespace can
# make identical categories appear to be different.
#
# For example:
#
# "Sales"
# " Sales "
# "SALES"
#
# These all represent the same department.

# str.strip() removes leading and trailing whitespace.
#
# str.upper() converts all letters to uppercase.
#
# Combining these methods is called method chaining.


# ------------------------------------------------------------
# CLEAN EMPLOYEE NAMES
# ------------------------------------------------------------

clean_data["Name"] = (
    clean_data["Name"].str.strip().str.upper()
)


# ------------------------------------------------------------
# CLEAN DEPARTMENT NAMES
# ------------------------------------------------------------

clean_data["Department"] = (
    clean_data["Department"].str.strip().str.upper()
)

print("\nTASK 4.7 - Standardized Text Values:")
print(clean_data)


# ============================================================
# FINAL DATA INSPECTION
# ============================================================

# Use the inspection techniques learned in Task 3
# to verify our final cleaned dataset.

print("\nFINAL CLEANED DATAFRAME:")
print(clean_data)

# Confirm the number of rows and columns.

print("\nFinal shape:", clean_data.shape)

# Check every column for missing values.

print("\nMissing values by column:")
print(clean_data.isna().sum())

# Display the final DataFrame summary.

print("\nFinal DataFrame Information:")
clean_data.info()

# Compare the original and cleaned dataset sizes.

print("\nOriginal dataset shape:", dirty_data.shape)
print("Cleaned dataset shape:", clean_data.shape)

# The original dataset should remain unchanged.
# Original shape: (7, 5)
# Cleaned shape:  (6, 5)