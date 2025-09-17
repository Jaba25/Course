# Task 3D: Nested Dictionaries and Complex Data
# Working with dictionaries inside dictionaries

# TODO: Create a company employee database
# Structure: nested dictionaries with employee info
company = {
    "employees": {
        "emp001": {
            "name": "Alice Johnson",
            "department": "Engineering",
            "salary": 75000,
            "skills": ["Python", "JavaScript", "SQL"],
            "manager": "emp003"
        },
        "emp002": {
            "name": "Bob Smith", 
            "department": "Marketing",
            "salary": 55000,
            "skills": ["Social Media", "Analytics"],
            "manager": "emp003"
        }
    },
    "departments": {
        "Engineering": {"budget": 500000, "head": "emp003"},
        "Marketing": {"budget": 200000, "head": "emp003"}
    }
}

# TODO: Add a new employee to the company

# Your original answer:
# company["employees"]["emp003"]=({"name": "jaba",
# "department": "IT", "salary": 120000, "skills": ["Python", "Django"],
# "manager": "emp003"})

# Fixed version (remove extra parentheses):
company["employees"]["emp003"] = {
    "name": "jaba",
    "department": "IT", 
    "salary": 120000, 
    "skills": ["Python", "Django"],
    "manager": None  # CEO has no manager
}
print(company)

# TODO: Print all employee names and their departments
# Your original answer was close but mixed up the task:
# names = [emp["name"] for emp in company["employees"].values()]
# departments = [dep for dep in company["departments"].values()]
# print(f"name {names}: department {departments}")

# Fixed version (print each employee with their department):
for emp_id, emp_data in company["employees"].items():
    print(f"{emp_data['name']} works in {emp_data['department']}")

# TODO: Find all employees in "Engineering" department
Engineering = [emp for emp in company["employees"].values() if emp["department"] == "Engineering"]
print(Engineering)


# TODO: Calculate total salary cost for the company
salary = sum(sal["salary"] for sal in company["employees"].values())
print(salary)

# TODO: Find employees who know "Python"
python = [py["name"] for py in company["employees"].values() if "Python" in py["skills"]]
print(python)


# TODO: Update an employee's salary

company["employees"]["emp001"]["salary"] = 80000


# TODO: Create a function that finds an employee by name
def Findname(name):
    for emp, details in company["employees"].items():
        if details["name"] == name:
            return {emp: details}
    return f"no employee found"

result = Findname("jaba")
print(f"Found employee: {result}")


# BONUS: Create a reporting system
# - Average salary by department
# - List all skills across all employees
# - Find employees without managers

def average_salary():
    dept_salaries = {}

    for emp_data in company["employees"].values():
        dept = emp_data["department"]
        if dept not in dept_salaries:
            dept_salaries[dept] = []
        dept_salaries[dept].append(emp_data["salary"])

    averages = {}
    for dept, salaries in dept_salaries.items():
        averages[dept] = sum(salaries) / len(salaries)

    return averages

print(average_salary())


def all_skills():
    all_skills = []
    for emp_data in company["employees"].values():
        all_skills.extend(emp_data["skills"])

    unique_skills = list(set(all_skills))
    return unique_skills

print(all_skills())


def employees_without_managers():
    no_manager = []
    for emp_id, emp_data in company["employees"].items():
        if emp_data.get("manager") is None:
            no_manager.append(emp_data["name"])
    return no_manager

print(employees_without_managers())

print("Task 3D completed!")