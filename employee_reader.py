import json


def load_employee_ids(file_name):

    with open(file_name, "r") as employee_file:
        employee_ids = json.load(employee_file)

    return employee_ids


def is_employee(customer_id):

    employee_ids = load_employee_ids(
        "F:\learn\Python\employee_system\employees_id.json"
    )

    return customer_id in employee_ids