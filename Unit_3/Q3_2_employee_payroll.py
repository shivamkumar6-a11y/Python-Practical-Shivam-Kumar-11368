# Name: <Shivam Kumar> | Roll No: <11368> | Unit: 3 | Question: 3.2
# University Employee & Payroll System (Inheritance + Polymorphism)


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<12}{self.department:<12}"
                f"{type(self).__name__:<18}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        return (self.base_salary
                + self.base_salary * self.hra_pct / 100
                + self.base_salary * self.da_pct / 100
                + self.bonus)


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100
        return self.base_salary * factor if self.attendance_pct >= 75 else self.base_salary * factor * 0.8


def main():
    staff = [
        FullTimeEmployee(1, "Asha", "CS", 60000, 20, 10, 5000),
        FullTimeEmployee(2, "Ravi", "Maths", 55000, 20, 10, 3000),
        PartTimeEmployee(3, "Neha", "Physics", 500, 80),
        PartTimeEmployee(4, "Karan", "CS", 450, 60),
        Intern(5, "Isha", "CS", 12000, 90),
        Intern(6, "Aman", "Maths", 10000, 70),
    ]
    print("\n" + "=" * 62)
    print("                MONTHLY PAYROLL REPORT")
    print("=" * 62)
    print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<18}{'Salary':>12}")
    print("-" * 62)
    total = 0
    for e in staff:                                  # polymorphic call
        sal = e.calculate_salary()
        total += sal
        print(f"{e.display_info()}{sal:>12,.2f}")
    print("-" * 62)
    print(f"{'TOTAL EXPENDITURE':<48}{total:>14,.2f}")


if __name__ == "__main__":
    main()
