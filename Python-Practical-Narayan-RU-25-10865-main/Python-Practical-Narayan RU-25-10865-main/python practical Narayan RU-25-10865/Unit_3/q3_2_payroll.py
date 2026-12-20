# Name: Piyush Kumar | Roll No: RU-25-10964 | Unit: 3 | Question: 3.2
class Employee:
    def __init__(self, emp_id, name, dept, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.dept} | Salary: {self.calculate_salary():.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, dept, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, dept, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, dept, rate, hours):
        super().__init__(emp_id, name, dept, 0)
        self.rate, self.hours = rate, hours

    def calculate_salary(self):
        return self.rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, dept, stipend, attendance):
        super().__init__(emp_id, name, dept, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance

employees = [
    FullTimeEmployee("E101", "Aarav", "IT", 40000, 8000, 4000, 5000),
    PartTimeEmployee("E102", "Neha", "HR", 500, 40),
    Intern("E103", "Rohan", "AI", 15000, 0.9),
]

total = 0
for emp in employees:
    print(emp.display_info())
    total += emp.calculate_salary()
print(f"Total Monthly Payroll: {total:.2f}")
