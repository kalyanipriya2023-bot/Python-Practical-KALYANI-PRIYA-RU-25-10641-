class Employee:
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float) -> None:
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self) -> float:
        return self.base_salary

    def display_info(self) -> str:
        return f"{self.emp_id} | {self.name} ({self.department}) -> Rs.{self.calculate_salary():.2f}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id: str, name: str, department: str, base_salary: float, bonus: float = 5000.0) -> None:
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self) -> float:
        hra = 0.20 * self.base_salary
        da = 0.15 * self.base_salary
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id: str, name: str, department: str, hourly_rate: float, hours_worked: int) -> None:
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id: str, name: str, department: str, stipend: float, attendance_factor: float) -> None:
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self) -> float:
        return self.base_salary * self.attendance_factor


if __name__ == "__main__":
    staff: list[Employee] = [
        FullTimeEmployee("E101", "Dr. Rao", "CSE", 60000.0, bonus=8000.0),
        PartTimeEmployee("E102", "Prof. Sen", "Math", hourly_rate=900.0, hours_worked=40),
        Intern("E103", "Kalyani", "AI Lab", stipend=15000.0, attendance_factor=0.92),
    ]
    print("=== Monthly Payroll Report ===")
    total_expenditure = 0.0
    for emp in staff:
        print(emp.display_info())
        total_expenditure += emp.calculate_salary()
    print(f"Total Expenditure: Rs.{total_expenditure:.2f}")