
# Assignment 4: Introduction to Data Engineering

**Program:** Code the Dream — Python 100  
**Topic:** Pandas, Data Manipulation, and Data Cleaning  
**Status:** Completed — 18/18 unit tests passed  
**Review Status:** No revisions requested  
**Completed:** November 28, 2026

---

## Overview

This assignment introduced me to the fundamentals of data engineering using Python and Pandas. I learned how to create, manipulate, import, export, inspect, clean, and validate structured datasets.

As someone interested in computational biology and bioinformatics, I wanted to understand how these techniques could eventually be applied to scientific datasets and reproducible research workflows.

My goal was not simply to complete the assignment and pass the tests, but to understand what the code was doing, why certain methods were used, and how I could apply these concepts independently in future projects.

## Learning Objectives

Through this assignment, I practiced:

- Creating Pandas DataFrames from Python dictionaries.
- Adding and modifying DataFrame columns.
- Preserving original datasets using copies.
- Reading and writing CSV files.
- Reading structured JSON files.
- Combining multiple datasets.
- Inspecting DataFrame dimensions and data types.
- Identifying duplicate records.
- Handling missing and invalid values.
- Calculating means and medians.
- Performing basic statistical imputation.
- Standardizing dates and text.
- Writing reproducible data processing workflows.
- Running unit tests with pytest.
- Interpreting Python errors and terminal output.
- Using Git and GitHub for version control.

---

## My Learning Process

I approached this assignment using a combination of independent study, handwritten notes, experimentation, incremental development, and AI-assisted learning.

### Independent Study

I watched the instructional videos independently and read through the course materials. As I worked through the assignment, I asked additional questions whenever I encountered concepts or syntax that I wanted to understand better.

I wanted to understand the reasoning behind the code rather than simply memorize Python syntax.

### Handwritten Notes

I wrote notes by hand in my Notes app using my Apple Pencil.

Writing things down gave me an additional way to process information, organize my thoughts, and reinforce concepts outside of the code editor.

I find it helpful to approach technical concepts through more than one learning method.

### Incremental Development

Rather than writing the entire assignment at once, I wrote code in small chunks and ran it as I progressed.

My general workflow was:

1. Read the assignment instructions.
2. Review the relevant course materials.
3. Ask questions about unfamiliar concepts.
4. Write a small section of code.
5. Run the code.
6. Inspect the output.
7. Run the relevant unit tests.
8. Troubleshoot any errors.
9. Document what I learned.
10. Continue to the next section.

This helped me isolate problems instead of trying to troubleshoot an entire program at once.

### AI-Assisted Learning

I used ChatGPT as a supplementary tutor, coding assistant, and debugging resource throughout this assignment.

I specifically asked ChatGPT to walk me through the answers in simple terms so that I could write the code and understand what each section was doing.

ChatGPT assisted me with:

- Breaking down assignment requirements.
- Reviewing the GitHub repository and instructor-provided tests.
- Providing code examples.
- Explaining Python and Pandas syntax.
- Adding detailed educational comments throughout the code.
- Explaining terminal commands.
- Interpreting error messages.
- Troubleshooting missing files.
- Understanding unit test results.
- Preparing Git commands.
- Documenting my learning process.

The implementation was developed with substantial AI assistance, including commented code examples that I worked through incrementally.

I intentionally requested detailed comments because I wanted my Python file to serve as a learning resource that I could revisit later.

AI was not always correct. I documented mistakes made by both myself and ChatGPT throughout the assignment.

This reinforced the importance of verifying AI-generated guidance against actual code, documentation, files, and test results.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| Pandas | Data manipulation and analysis |
| pytest | Automated unit testing |
| CSV | Tabular data storage |
| JSON | Structured data storage |
| Visual Studio Code | Development environment |
| PowerShell | Terminal and file management |
| Git | Version control |
| GitHub | Repository hosting and assignment submission |
| Apple Pencil and Notes | Handwritten learning notes |
| ChatGPT | Supplementary learning and debugging |

---

## Project Structure

    assignment4/
    ├── assignment4.py
    ├── assignment4-test.py
    ├── additional_employees.json
    ├── dirty_data.csv
    ├── employees.csv
    └── README.md

### File Descriptions

| File | Description |
|---|---|
| assignment4.py | Main Python implementation |
| assignment4-test.py | Instructor-provided automated tests |
| additional_employees.json | Additional employee records created for Task 2 |
| dirty_data.csv | Instructor-provided dataset containing inconsistent and missing data |
| employees.csv | CSV file generated during Task 1 |
| README.md | Assignment documentation and learning reflection |

---

## Task 1: Creating and Manipulating DataFrames

### Objective

Learn how to create a DataFrame from a Python dictionary, modify its contents, and export it to a CSV file.

### Original Dataset

| Name | Age | City |
|---|---:|---|
| Alice | 25 | New York |
| Bob | 30 | Los Angeles |
| Charlie | 35 | Chicago |

### Implementation

I created the original DataFrame using:

    task1_data_frame = pd.DataFrame(data)

I then created a copy of the original DataFrame and added a Salary column.

    task1_with_salary = task1_data_frame.copy()

    task1_with_salary["Salary"] = [
        70000,
        80000,
        90000
    ]

Next, I created another copy and increased every employee's age by one.

    task1_older = task1_with_salary.copy()

    task1_older["Age"] = task1_older["Age"] + 1

Finally, I exported the updated dataset.

    task1_older.to_csv("employees.csv", index=False)

### Final Dataset

| Name | Age | City | Salary |
|---|---:|---|---:|
| Alice | 26 | New York | 70000 |
| Bob | 31 | Los Angeles | 80000 |
| Charlie | 36 | Chicago | 90000 |

### What I Learned

The `copy()` method allows me to preserve an original DataFrame while making changes to another version.

I also learned that Pandas supports vectorized operations, which allow me to modify an entire column without writing a traditional for loop.

The `index=False` argument prevents Pandas from exporting the row index as an additional CSV column.

### Tests

- test_data_frame_from_dictionary
- test_added_column
- test_increment_column
- test_write_csv

**Result: 4/4 passed**

---

## Task 2: Loading Data from CSV and JSON

### Objective

Learn how to import data from different file formats and combine multiple datasets.

### Reading CSV Data

I imported the employee dataset generated in Task 1.

    task2_employees = pd.read_csv("employees.csv")

### Creating JSON Data

I created a separate JSON file containing two additional employees.

    [
        {
            "Name": "Eve",
            "Age": 28,
            "City": "Miami",
            "Salary": 60000
        },
        {
            "Name": "Frank",
            "Age": 40,
            "City": "Seattle",
            "Salary": 95000
        }
    ]

I then imported the JSON file into a DataFrame.

    json_employees = pd.read_json(
        "additional_employees.json"
    )

### Combining DataFrames

I combined the CSV and JSON datasets using `pd.concat()`.

    more_employees = pd.concat(
        [task2_employees, json_employees],
        ignore_index=True
    )

The `ignore_index=True` argument generates a new sequential index instead of preserving the separate indexes from the original datasets.

### Combined Dataset

| Index | Name | Age | City | Salary |
|---:|---|---:|---|---:|
| 0 | Alice | 26 | New York | 70000 |
| 1 | Bob | 31 | Los Angeles | 80000 |
| 2 | Charlie | 36 | Chicago | 90000 |
| 3 | Eve | 28 | Miami | 60000 |
| 4 | Frank | 40 | Seattle | 95000 |

### What I Learned

CSV and JSON files organize information differently, but Pandas can convert both formats into DataFrames.

I also learned the importance of checking whether a file exists before attempting to read it.

Combining datasets from different sources is a fundamental part of data integration.

### Tests

- test_read_data_frame_from_csv
- test_read_data_frame_from_json
- test_concat_json_employees

**Result: 3/3 passed**

---

## Task 3: Data Inspection

### Objective

Learn how to inspect a dataset before performing additional analysis or transformations.

### Methods and Attributes

I used the following operations:

    first_three = more_employees.head(3)

    last_two = more_employees.tail(2)

    employee_shape = more_employees.shape

    more_employees.info()

### Results

| Operation | Result |
|---|---|
| head(3) | Alice, Bob, Charlie |
| tail(2) | Eve, Frank |
| shape | (5, 4) |
| info() | Data types, non-null counts, index, and memory usage |

### Methods vs. Attributes

One important distinction I learned was the difference between methods and attributes.

Methods are called using parentheses because they perform operations.

Attributes provide information about an object and do not necessarily require parentheses.

For example:

    more_employees.head(3)

    more_employees.shape

Using `shape()` instead of `shape` would attempt to call a tuple as a function and cause a TypeError.

I also learned that `info()` prints its own summary and returns None, so wrapping it inside another print statement is unnecessary.

### What I Learned

Before analyzing a dataset, I should understand:

- How many observations it contains.
- How many variables it contains.
- What types of data are present.
- Whether any values are missing.
- Whether the data was imported correctly.

### Tests

- test_head
- test_tail
- test_shape

**Result: 3/3 passed**

The `info()` method was also implemented, although the instructor did not provide a separate automated test for it.

---

## Task 4: Data Cleaning and Preprocessing

### Objective

Learn how to transform an inconsistent dataset into a cleaner, more standardized dataset suitable for analysis.

### Problems Identified

The original dataset contained:

- Duplicate employee records.
- Missing age values.
- Invalid salary placeholders.
- Inconsistent date formats.
- Inconsistent capitalization.
- Extra whitespace.

### Step 1: Preserve the Original Dataset

    dirty_data = pd.read_csv("dirty_data.csv")

    clean_data = dirty_data.copy()

I preserved the original dataset and performed all cleaning operations on a separate copy.

This is particularly important for reproducible research because the original data remains available for comparison and verification.

### Step 2: Remove Duplicate Records

    clean_data.drop_duplicates(inplace=True)

The original dataset contained seven rows, including a duplicate record for Bob.

After removing the duplicate, six rows remained.

I removed duplicates before calculating statistical measures to avoid counting the same observation twice.

### Step 3: Convert Age to Numeric

    clean_data["Age"] = pd.to_numeric(
        clean_data["Age"],
        errors="coerce"
    )

The `errors="coerce"` argument converts invalid numerical values into missing values rather than stopping the program.

### Step 4: Clean and Convert Salary

The Salary column contained placeholders such as:

- unknown
- n/a

Some values also contained extra whitespace.

I standardized the strings before replacing invalid values.

    clean_data["Salary"] = (
        clean_data["Salary"]
        .astype("string")
        .str.strip()
    )

    clean_data["Salary"] = (
        clean_data["Salary"].replace(
            ["unknown", "n/a"],
            pd.NA
        )
    )

    clean_data["Salary"] = pd.to_numeric(
        clean_data["Salary"],
        errors="coerce"
    )

Stripping whitespace before replacement helps ensure that placeholders are recognized correctly.

### Step 5: Fill Missing Values

Replacing missing values with estimated values is known as imputation.

For this assignment, I used mean imputation for Age and median imputation for Salary.

#### Mean Age

Known ages:

    29, 32, 41, 24, 32

Calculation:

    (29 + 32 + 41 + 24 + 32) / 5 = 31.6

Implementation:

    mean_age = clean_data["Age"].mean()

    clean_data["Age"] = (
        clean_data["Age"]
        .astype(float)
        .fillna(mean_age)
    )

Charlie's missing age was replaced with 31.6.

#### Median Salary

Known salaries in ascending order:

    50000, 65000, 70000, 75000

Calculation:

    (65000 + 70000) / 2 = 67500

Implementation:

    median_salary = clean_data["Salary"].median()

    clean_data["Salary"] = (
        clean_data["Salary"]
        .astype(float)
        .fillna(median_salary)
    )

Bob and Dana's missing salaries were replaced with 67500.

I learned that the median is generally less sensitive to extreme values than the mean.

However, imputation introduces estimated information into a dataset. In scientific research, I would need to investigate why values are missing before deciding whether imputation is appropriate.

### Step 6: Standardize Date Formats

The Hire Date column contained multiple date formats.

Examples:

    2021/01/15
    2020-03-18
    3/25/2019

I first removed extra whitespace.

    clean_data["Hire Date"] = (
        clean_data["Hire Date"].str.strip()
    )

I then converted the values to datetime objects.

    clean_data["Hire Date"] = pd.to_datetime(
        clean_data["Hire Date"],
        format="mixed",
        errors="coerce"
    )

Using `format="mixed"` allows Pandas to interpret multiple date formats within the same column.

I also learned that NaT stands for Not a Time and represents missing or invalid datetime information.

### Step 7: Standardize Text

I removed unnecessary whitespace and standardized employee names and departments to uppercase.

    clean_data["Name"] = (
        clean_data["Name"].str.strip().str.upper()
    )

    clean_data["Department"] = (
        clean_data["Department"]
        .str.strip()
        .str.upper()
    )

Combining multiple operations in a single expression is called method chaining.

### Final Cleaned Dataset

| Name | Age | Salary | Hire Date | Department |
|---|---:|---:|---|---|
| ALICE | 29.0 | 50000 | 2021-01-15 | SALES |
| BOB | 32.0 | 67500 | 2020-03-18 | MARKETING |
| CHARLIE | 31.6 | 70000 | 2019-03-25 | MARKETING |
| DANA | 41.0 | 67500 | 2020-12-01 | HR |
| EVE | 24.0 | 65000 | 2021-06-07 | HR |
| FRANK | 32.0 | 75000 | 2019-07-11 | SALES |

### Data Quality Summary

| Measurement | Before | After |
|---|---:|---:|
| Rows | 7 | 6 |
| Columns | 5 | 5 |
| Duplicate records | 1 | 0 |
| Missing or invalid ages | 1 | 0 |
| Missing or invalid salaries | 3 | 0 |
| Inconsistent date formats | Yes | No |
| Inconsistent capitalization | Yes | No |

The original salary count includes the duplicate employee record.

The cleaned dataset remains in memory as `clean_data`. Exporting it to another CSV file was not required for this assignment.

### Tests

- test_dirty_data_read
- test_no_duplicate_rows
- test_age_numeric
- test_salary_numeric
- test_no_missing_age_or_salary
- test_hire_date_datetime
- test_department_uppercase
- test_hire_date_notNAT

**Result: 8/8 passed**

---

## Mistakes, Errors, and Troubleshooting

I wanted to document mistakes made throughout this assignment because debugging is an important part of learning software development.

This section includes mistakes made by both myself and ChatGPT.

### Error 1: Attempting to Read a Missing JSON File

While working on Task 2, I encountered:

    FileNotFoundError:
    File additional_employees.json does not exist

#### Cause

I attempted to read the JSON file before it existed in my working directory.

#### Investigation

I inspected the directory using PowerShell.

    dir

I then checked whether the specific file existed.

    Test-Path additional_employees.json

The terminal returned:

    False

#### Resolution

I created the JSON file in the correct assignment directory, added the required employee information, and saved it.

#### Lesson Learned

Reading a file and creating a file are different operations.

The `pd.read_json()` method requires an existing file.

I should verify filenames, file locations, and working directories before attempting to import data.

---

### Error 2: Pytest Could Not Collect Tests

During the missing JSON file error, pytest reported:

    collected 0 items / 1 error

#### Cause

The test file imports assignment4.py.

Because Python encountered a FileNotFoundError while importing my program, pytest could not finish collecting the tests.

#### Resolution

I resolved the missing JSON file error and ran the tests again.

#### Lesson Learned

A test collection error is different from a failed unit test.

Sometimes the underlying program must be corrected before the testing framework can begin evaluating individual tests.

---

### Error 3: Attempting to Create an Existing File

After resolving the JSON issue, I attempted to run:

    New-Item additional_employees.json -ItemType File

PowerShell reported that the file already existed.

#### Cause

I attempted to create a file that had already been created successfully.

ChatGPT had also repeated file creation instructions without first confirming whether the earlier problem had already been resolved.

#### Resolution

I recognized that the file was already present and did not need to be recreated.

#### Lesson Learned

Before creating or overwriting files, I should check the current state of my working directory.

Not every terminal error requires changing Python code.

---

### Error 4: Incorrect Test Count Provided by AI

ChatGPT initially predicted that running the three Task 2 tests would produce:

    3 passed, 12 deselected

However, the complete assignment contained 18 tests.

The correct result was:

    3 passed, 15 deselected

#### Cause

ChatGPT provided an incorrect prediction about the total number of tests.

#### Resolution

I verified the actual test count using my terminal output and the instructor-provided test file.

#### Lesson Learned

AI-generated explanations and predictions should be verified against actual execution results.

A confident answer is not necessarily an accurate answer.

---

### Error 5: Confusing Expected Results with Verified Results

Throughout the assignment, ChatGPT provided examples of what the output and test results should look like.

These examples were useful, but they were predictions until I executed the code myself.

#### Lesson Learned

I should distinguish between:

- Expected output.
- Actual output.
- Predicted test results.
- Verified test results.

The final confirmation of my assignment came from running the complete test suite locally.

---

## Preventative Technical Decisions

Not every potential problem became an actual error.

Some decisions were made to prevent problems before they occurred.

| Decision | Reason |
|---|---|
| Use copy() | Preserve original datasets |
| Use index=False | Prevent an unnecessary CSV column |
| Use ignore_index=True | Generate sequential row indexes |
| Remove duplicates first | Avoid biased statistical calculations |
| Strip salary whitespace | Recognize invalid placeholders correctly |
| Use errors="coerce" | Represent invalid values as missing |
| Convert numeric columns to float | Support decimal imputation values |
| Use format="mixed" | Handle inconsistent date formats |
| Standardize text | Reduce inconsistent categories |
| Inspect missing values | Verify the effectiveness of cleaning |
| Use exact variable names | Meet instructor-provided test requirements |
| Stage specific Git files | Avoid committing environment and cache files |

---

## Pandas Reference Guide

| Method or Attribute | Purpose |
|---|---|
| pd.DataFrame() | Create a DataFrame |
| copy() | Create a separate copy |
| to_csv() | Export data to CSV |
| pd.read_csv() | Import CSV data |
| pd.read_json() | Import JSON data |
| pd.concat() | Combine DataFrames |
| head() | Inspect the first rows |
| tail() | Inspect the last rows |
| shape | Return DataFrame dimensions |
| info() | Display a DataFrame summary |
| drop_duplicates() | Remove duplicate records |
| pd.to_numeric() | Convert values to numeric types |
| replace() | Replace specified values |
| isna() | Identify missing values |
| sum() | Calculate totals |
| mean() | Calculate the arithmetic average |
| median() | Calculate the median |
| fillna() | Replace missing values |
| astype() | Convert data types |
| pd.to_datetime() | Convert values to datetime |
| str.strip() | Remove surrounding whitespace |
| str.upper() | Convert text to uppercase |

---

## Important Terminology

### DataFrame

A two-dimensional data structure containing rows and columns.

### Series

A one-dimensional labeled data structure, such as an individual DataFrame column.

### Data Ingestion

Importing information from one or more data sources.

### Data Integration

Combining information from multiple sources into a unified dataset.

### Data Cleaning

Identifying and resolving missing, invalid, duplicate, or inconsistent information.

### Imputation

Replacing missing values with estimated values.

### NaN

Not a Number. Commonly used to represent missing numerical data.

### NaT

Not a Time. Used to represent missing datetime information.

### Vectorization

Performing operations on entire arrays or columns without explicitly writing individual Python loops.

### Method Chaining

Combining multiple methods in a single expression.

### Reproducibility

The ability to repeat a workflow and obtain consistent results using the same inputs and procedures.

---

## Running the Project

### Requirements

- Python
- Pandas
- pytest

The repository includes a requirements.txt file containing the course dependencies.

From the repository root:

    pip install -r requirements.txt

Navigate to the assignment directory:

    cd assignment4

Run the Python program:

    python assignment4.py

Run the complete test suite:

    pytest -v assignment4-test.py

The program uses relative file paths, so it should be run from the assignment4 directory.

---

## Testing and Validation

I ran individual sections of the assignment throughout development.

After completing Task 4, I ran the complete test suite.

### Final Results

| Task | Tests Passed | Total Tests |
|---|---:|---:|
| Task 1: Creating DataFrames | 4 | 4 |
| Task 2: Loading Data | 3 | 3 |
| Task 3: Data Inspection | 3 | 3 |
| Task 4: Data Cleaning | 8 | 8 |
| Total | 18 | 18 |

**Final success rate: 100%**

    18 passed

These results were verified through my local terminal.

I also received assignment feedback indicating that no revisions were required.

---

## Version Control and GitHub

I used Git to track my work and GitHub to submit the completed assignment.

My assignment was committed to a separate branch named assignment4.

I successfully pushed the branch using:

    git push -u origin assignment4

The terminal confirmed that the remote branch was created and that my local branch was configured to track it.

Repository:

https://github.com/rinnyssance/python_homework

Assignment branch:

https://github.com/rinnyssance/python_homework/tree/assignment4

---

## Limitations and Future Improvements

Although all automated tests passed, passing tests does not necessarily mean that a program cannot be improved.

Potential improvements include:

- Organizing repeated operations into reusable functions.
- Using pathlib for more flexible file paths.
- Separating data processing from printed output.
- Adding explicit validation for required input columns.
- Adding tests for exact imputed values.
- Adding tests for employee name capitalization.
- Adding tests for whitespace removal.
- Exporting the cleaned dataset when needed.
- Using logging instead of repeated print statements.
- Recording which values were imputed.
- Investigating more advanced missing-data techniques.
- Improving my understanding of shallow and deep copies.

My current implementation contains extensive comments because I am using it as an educational reference.

In a future production project, I would aim for more concise comments, modular functions, and stronger input validation.

---

## Applications to Computational Biology

My long-term interest is computational biology, particularly bioinformatics and systems biology.

The skills introduced in this assignment are directly relevant to working with biological datasets.

Potential applications include:

| Skill | Scientific Application |
|---|---|
| Reading CSV files | Importing gene expression measurements |
| Reading JSON files | Retrieving structured information from scientific APIs |
| Combining datasets | Integrating compatible experimental datasets |
| Inspecting data | Reviewing samples, features, and data types |
| Removing duplicates | Identifying redundant observations |
| Handling missing values | Investigating incomplete experimental measurements |
| Standardizing text | Normalizing metadata and identifiers |
| Converting dates | Organizing longitudinal research data |
| Preserving original data | Supporting reproducible research |
| Automated testing | Validating computational research workflows |

Biological datasets often require more specialized quality-control procedures than the employee datasets used in this assignment.

For example, duplicate biological observations may represent legitimate experimental replicates rather than errors.

Similarly, replacing missing values with averages may introduce bias or distort biological variation.

I want to continue developing the technical skills and scientific judgment necessary to make appropriate decisions when working with real research data.

---

## Mindset Assignment: Curiosity to Learn

### Something I Was Curious About

Recently, I became curious about light microscopy and how I could develop software to accompany a microscope.

I purchased a microscope because I wanted to explore biology outside of a traditional classroom setting.

I have been exploring how microscopes work, how microscopic images can be transferred to a computer, and how I could potentially use Python to analyze those images.

As someone interested in computational biology, I enjoy finding ways to connect what I am learning in programming with my interests in science.

Sometimes learning one concept leads me down an entirely different rabbit hole, but I think that is part of what makes learning enjoyable for me.

### Understanding the Why Behind Best Practices

One best practice I encountered was creating a copy of a dataset before making changes to it.

Although I understand that copying helps preserve the original data, I want to better understand how Python stores objects in memory and why assigning an existing variable to another variable is not necessarily the same as creating a copy.

I can explore this by reading Python and Pandas documentation, writing small experiments, and observing what happens when I modify data with and without using copy().

I do not want to develop a habit of memorizing syntax without understanding the reasoning behind it.

---

## Personal Reflection

The most important thing from this assignment was developing a better understanding of how data moves through a processing pipeline, from its original format to a cleaned and validated dataset.

I also learned that debugging is not separate from learning how to program. It is part of the process.

Watching instructional videos, reading independently, asking questions, writing handwritten notes, experimenting with small sections of code, and continuously testing helped me approach this assignment from multiple perspectives.

Using AI also reinforced the importance of critical thinking. Although ChatGPT was helpful in explaining concepts and providing code examples, some of its predictions and instructions were incorrect.

I learned to use actual terminal output and test results to verify its guidance.

Moving forward, I want to become increasingly independent in writing Python code, interpreting documentation, troubleshooting errors, and designing reproducible data workflows.

My goal is to build programming fundamentals that will allow me to work confidently with more complex scientific datasets and eventually contribute to computational biology research.

---

## References and Learning Resources

- Code the Dream instructional videos and course materials
- Instructor-provided Assignment 4 requirements
- Instructor-provided pytest test suite
- Python Documentation: https://docs.python.org/3/
- Pandas Documentation: https://pandas.pydata.org/docs/
- pytest Documentation: https://docs.pytest.org/
- Git Documentation: https://git-scm.com/doc
- ChatGPT-assisted explanations and debugging

---

## Acknowledgments

Thank you to Code the Dream and its instructors for providing the learning materials, assignments, and opportunities to develop my programming skills.

This README documents my learning process, including independent study, AI-assisted development, experimentation, troubleshooting, and reflection.

**Completed with 18/18 passing tests.**
