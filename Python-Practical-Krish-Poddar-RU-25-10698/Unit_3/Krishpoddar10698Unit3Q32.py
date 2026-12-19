# Name: Krish Poddar | Roll No: RU-25-10698 | Unit: 3 | Question: 3.2
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.department} | Salary: {self.calculate_salary():.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, *args, hourly_rate, hours_worked):
        super().__init__(*args)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, *args, stipend, attendance_percent):
        super().__init__(*args)
        self.stipend, self.attendance_percent = stipend, attendance_percent

    def calculate_salary(self):
        return self.stipend * self.attendance_percent / 100

employees = [
    FullTimeEmployee("E101", "Asha", "IT", 30000, hra=6000, da=3000, bonus=2500),
    PartTimeEmployee("E102", "Ravi", "Support", 0, hourly_rate=500, hours_worked=40),
    Intern("E103", "Mina", "AI", 0, stipend=12000, attendance_percent=90),
]

print("--- Monthly Payroll Report ---")
for employee in employees:
    print(employee.display_info())
print("Total monthly expenditure:", sum(employee.calculate_salary() for employee in employees))
