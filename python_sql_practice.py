
import sqlite3

# Connect to existing database
connection = sqlite3.connect("technova.db")

cursor = connection.cursor()

# Get employee details using SQL
cursor.execute("""
SELECT employee_id, employee_name, department, salary
FROM employees
""")

employees = cursor.fetchall()

# Display using Python
print("\n===== TECHNOVA EMPLOYEE LIST =====")

for employee in employees:
    print("--------------------------------")
    print("ID:", employee[0])
    print("Name:", employee[1])
    print("Department:", employee[2])
    print("Salary:", employee[3])

print("--------------------------------")
print("Total Employees:", len(employees))


# Employee Search

print("\n===== EMPLOYEE SEARCH =====")

search_id = input("Enter Employee ID: ")

cursor.execute(
    """
    SELECT *
    FROM employees
    WHERE employee_id = ?
    """,
    (search_id,)
)

employee = cursor.fetchone()

if employee:
    print("\nEMPLOYEE FOUND")
    print("ID:", employee[0])
    print("Name:", employee[1])
    print("Age:", employee[2])
    print("Department:", employee[3])
    print("Salary:", employee[4])

else:
    print("Employee Not Found!")



# New Employee Registration
print("\n===== NEW EMPLOYEE REGISTRATION =====")

add_choice = input("Do you want to add a new employee? (yes/no): ")

if add_choice.lower() == "yes":

    new_id = input("Enter Employee ID: ")
    new_name = input("Enter Employee Name: ")
    new_age = int(input("Enter Age: "))
    new_department = input("Enter Department: ")
    new_salary = float(input("Enter Salary: "))

    # Check whether Employee ID already exists
    cursor.execute(
        "SELECT employee_id FROM employees WHERE employee_id = ?",
        (new_id,)
    )

    existing_employee = cursor.fetchone()

    if existing_employee:
        print("Employee ID Already Exists!")

    else:
        cursor.execute("""
        INSERT INTO employees
        (employee_id, employee_name, age, department, salary)
        VALUES (?, ?, ?, ?, ?)
        """, (new_id, new_name, new_age, new_department, new_salary))

        connection.commit()
        print("Employee Registered Successfully!")



# Employee Salary Update

print("\n===== EMPLOYEE SALARY UPDATE =====")

update_id = input("Enter Employee ID: ")
new_salary = float(input("Enter New Salary: "))

cursor.execute("""
UPDATE employees
SET salary = ?
WHERE employee_id = ?
""", (new_salary, update_id))

connection.commit()

if cursor.rowcount > 0:
    print("Salary Updated Successfully!")
else:
    print("Employee Not Found!")


connection.close()
