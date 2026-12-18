# Challenge 4 — Payroll with inheritance

class Employee:
    def __init__(self, name, monthly_salary):
        self.name = name
        self.monthly_salary = monthly_salary

    def annual_pay(self):
        return self.monthly_salary * 12


class Manager(Employee):
    def __init__(self, name, monthly_salary, bonus):
        super().__init__(name, monthly_salary)
        self.bonus = bonus

    def annual_pay(self):
        return super().annual_pay() + self.bonus


class Intern(Employee):
    def __init__(self, name, monthly_salary, months):
        super().__init__(name, monthly_salary)
        self.months = months

    def annual_pay(self):
        return self.monthly_salary * self.months


# Create employees
employees = [
    Employee("Asha", 55000),
    Manager("Meena", 90000, 150000),
    Intern("Ravi", 15000, 6),
    Employee("Arun", 64000)
]

# Sort employees by annual pay (highest first)
sorted_employees = sorted(
    employees,
    key=lambda person: person.annual_pay(),
    reverse=True
)

# Print employee details
for person in sorted_employees:
    print(
        person.name,
        type(person).__name__,
        person.annual_pay()
    )

# Calculate total payroll
total = sum(person.annual_pay() for person in employees)

print("Total payroll:", total)
