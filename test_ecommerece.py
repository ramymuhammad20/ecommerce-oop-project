from employee_reader import load_employee_ids
from employee_reader import is_employee


employee_ids = load_employee_ids(
    r"F:\learn\Python\employee_system\employees_id.json"
)


print("Employee IDs loaded successfully.")
print(employee_ids)
print(is_employee(1001))
print(type(employee_ids))