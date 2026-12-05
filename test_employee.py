from employee import Employee
from developer import Developer
from manager import Manager

employee1 = Employee(101, "john", "John@example.com")
employee2 = Employee(102, "peter", "peter@example.com")
employee3 = Employee(103, "rameesemployee_id", "rameesa@example.com")

print(employee1.display_details())
print(employee2.display_details())
print(employee3.display_details())


developer = Developer(201, "peter", "peter@example.com", "python")
print(developer.display_details())


manager = Manager(202,"keerthi", "keerthi@example.com", 5)
print(manager.display_details())
