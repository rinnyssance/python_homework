# Task 2

import csv
import traceback
import csv
import traceback
import os


def read_employees():
    employees = {}
    rows = []

    try:
        with open("../csv/employees.csv", "r") as csvfile:
            reader = csv.reader(csvfile)

            first = True

            for row in reader:
                if first:
                    employees["fields"] = row
                    first = False
                else:
                    rows.append(row)

            employees["rows"] = rows

    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()

        for trace in trace_back:
            stack_trace.append(
                f'File : {trace[0]} , Line : {trace[1]}, '
                f'Func.Name : {trace[2]}, Message : {trace[3]}'
            )

        print(f"Exception type: {type(e).__name__}")
        message = str(e)

        if message:
            print(f"Exception message: {message}")

        print(f"Stack trace: {stack_trace}")

    return employees


employees = read_employees()
print(employees)

# Task 3

def column_index(column_name):
    return employees["fields"].index(column_name)


employee_id_column = column_index("employee_id")

# Task Four

def first_name(row_number):
    first_name_column = column_index("first_name")
    return employees["rows"][row_number][first_name_column]

#Task Five

def employee_find(employee_id):

    def employee_match(row):
        return int(row[employee_id_column]) == employee_id

    matches = list(filter(employee_match, employees["rows"]))

    return matches

# Task 6

def employee_find_2(employee_id):
    matches = list(
        filter(
            lambda row: int(row[employee_id_column]) == employee_id,
            employees["rows"]
        )
    )
    return matches

#Task Seven

def sort_by_last_name():
    last_name_column = column_index("last_name")
    employees["rows"].sort(key=lambda row: row[last_name_column])
    return employees["rows"]


sort_by_last_name()
print(employees)

# Task 8

def employee_dict(row):
    employee = {}

    for index in range(len(employees["fields"])):
        field = employees["fields"][index]

        if field != "employee_id":
            employee[field] = row[index]

    return employee


print(employee_dict(employees["rows"][0]))

# Task 9

def all_employees_dict():
    all_employees = {}

    for row in employees["rows"]:
        employee_id = row[employee_id_column]
        all_employees[employee_id] = employee_dict(row)

    return all_employees


print(all_employees_dict())

# Task 10

def get_this_value():
    return os.getenv("THISVALUE")

#Task Eleven

import custom_module

def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)


set_that_secret("rinnyssance!")
print(custom_module.secret)

# Task 12

def read_minutes():

    def read_file(filename):
        result = {}
        rows = []

        with open(filename, "r") as csvfile:
            reader = csv.reader(csvfile)

            first = True

            for row in reader:
                if first:
                    result["fields"] = row
                    first = False
                else:
                    rows.append(tuple(row))

            result["rows"] = rows

        return result

    minutes1 = read_file("../csv/minutes1.csv")
    minutes2 = read_file("../csv/minutes2.csv")

    return minutes1, minutes2


minutes1, minutes2 = read_minutes()

print(minutes1)
print(minutes2)

# Task 13

def create_minutes_set():
    minutes1_set = set(minutes1["rows"])
    minutes2_set = set(minutes2["rows"])

    return minutes1_set.union(minutes2_set)


minutes_set = create_minutes_set()

from datetime import datetime

# Task 14

def create_minutes_list():
    minutes = list(minutes_set)

    minutes = list(
        map(
            lambda x: (
                x[0],
                datetime.strptime(x[1], "%B %d, %Y")
            ),
            minutes
        )
    )

    return minutes


minutes_list = create_minutes_list()
print(minutes_list)

# Task 14

def create_minutes_list():
    minutes = list(minutes_set)

    minutes = list(
        map(
            lambda x: (
                x[0],
                datetime.strptime(x[1], "%B %d, %Y")
            ),
            minutes
        )
    )

    return minutes


minutes_list = create_minutes_list()
print(minutes_list)

# Task 15

def write_sorted_list():
    minutes_list.sort(key=lambda x: x[1])

    converted_list = list(
        map(
            lambda x: (
                x[0],
                datetime.strftime(x[1], "%B %d, %Y")
            ),
            minutes_list
        )
    )

    with open("./minutes.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(minutes1["fields"])
        writer.writerows(converted_list)

    return converted_list


write_sorted_list()