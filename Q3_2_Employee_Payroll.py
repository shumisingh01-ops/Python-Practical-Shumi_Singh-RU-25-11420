# Name: YOUR NAME
# Roll Number: YOUR ROLL NUMBER
# Unit: 3 | Question: 3.2
# Employee payroll using inheritance and polymorphism

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              "Monthly salary: Rs.", round(self.calculate_salary(), 2))


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


employees = [
    FullTimeEmployee("E101", "Riya", "IT", 30000, 8000, 4000, 3000),
    PartTimeEmployee("E102", "Aman", "Sales", 500, 40),
    Intern("E103", "Neha", "HR", 10000, 0.90)
]

print("--- MONTHLY PAYROLL REPORT ---")
total = 0
for employee in employees:
    employee.display_info()
    total += employee.calculate_salary()

print("Total monthly expenditure: Rs.", round(total, 2))
