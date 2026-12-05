from employee import Employee
from developer import Developer
from manager import Manager

employees = [
    Employee(101, "john", "john@example.com"),
    Developer(102, "peter", "peter@example.com", "python"),
    Manager(103, "keerthi", "keerthi@example.com", 5)
]

for employee in employees:
    print(employee.display_details())