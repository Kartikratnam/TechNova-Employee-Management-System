
import sqlite3


# FUNCTION 1: SEARCH EMPLOYEE
def search_employee():

    connection = sqlite3.connect("technova.db")
    cursor = connection.cursor()

    employee_id = input("Enter Employee ID to Search: ")

    cursor.execute("""
        SELECT *
        FROM employees
        WHERE employee_id = ?
    """, (employee_id,))

    employee = cursor.fetchone()

    if employee:
        print("\n===== EMPLOYEE FOUND =====")
        print("Employee ID:", employee[0])
        print("Name:", employee[1])
        print("Age:", employee[2])
        print("Department:", employee[3])
        print("Salary:", employee[4])

    else:
        print("Employee Not Found!")

    connection.close()


# FUNCTION 2: UPDATE EMPLOYEE SALARY
def update_employee_salary():

    connection = sqlite3.connect("technova.db")
    cursor = connection.cursor()

    print("\n===== EMPLOYEE SALARY UPDATE =====")

    employee_id = input("Enter Employee ID: ")
    new_salary = float(input("Enter New Salary: "))

    cursor.execute("""
        UPDATE employees
        SET salary = ?
        WHERE employee_id = ?
    """, (new_salary, employee_id))

    connection.commit()

    if cursor.rowcount > 0:
        print("Salary Updated Successfully!")
    else:
        print("Employee Not Found!")

    connection.close()

# FUNCTION 3: VIEW ALL EMPLOYEES
def view_all_employees():

    connection = sqlite3.connect("technova.db")
    cursor = connection.cursor()

    print("\n===== ALL EMPLOYEES =====")

    cursor.execute("SELECT * FROM employees ORDER BY employee_id")

    employees = cursor.fetchall()

    for employee in employees:
        print("--------------------------------")
        print("ID:", employee[0])
        print("Name:", employee[1])
        print("Age:", employee[2])
        print("Department:", employee[3])
        print("Salary:", employee[4])

    print("--------------------------------")
    print("TOTAL EMPLOYEES:", len(employees))

    connection.close()

# FUNCTION 4: ADD NEW EMPLOYEE
def add_employee():

    connection = sqlite3.connect("technova.db")
    cursor = connection.cursor()

    print("\n===== ADD NEW EMPLOYEE =====")

    employee_id = input("Enter Employee ID: ").strip()

    cursor.execute(
        "SELECT employee_id FROM employees WHERE employee_id = ?",
        (employee_id,)
    )

    existing_employee = cursor.fetchone()

    if existing_employee:
        print("Employee ID Already Exists!")

    else:
        name = input("Enter Employee Name: ").strip()
        age = int(input("Enter Age: "))
        department = input("Enter Department: ").strip()
        salary = float(input("Enter Salary: "))

        cursor.execute("""
            INSERT INTO employees
            (employee_id, employee_name, age, department, salary)
            VALUES (?, ?, ?, ?, ?)
        """, (employee_id, name, age, department, salary))

        connection.commit()

        print("Employee Added Successfully!")

    connection.close()
# FUNCTION 5: DELETE EMPLOYEE

def delete_employee():
    connection = sqlite3.connect("technova.db")
    cursor = connection.cursor()

    print("\n===== DELETE EMPLOYEE =====")

    employee_id = input("Enter Employee ID to Delete: ").strip()

    cursor.execute(
        "SELECT employee_id, employee_name FROM employees WHERE employee_id = ?",
        (employee_id,)
    )

    employee = cursor.fetchone()

    if employee:
        print("Employee:", employee[0], "-", employee[1])

        confirm = input("Are you sure? (yes/no): ").strip().lower()

        if confirm == "yes":
            cursor.execute(
                "DELETE FROM employees WHERE employee_id = ?",
                (employee_id,)
            )

            connection.commit()
            print("Employee Deleted Successfully!")

        else:
            print("Delete Cancelled.")

    else:
        print("Employee Not Found!")

    connection.close()


# FUNCTION 6: DEPARTMENT-WISE EMPLOYEE COUNT

def department_employee_count():

    connection = sqlite3.connect("technova.db")
    cursor = connection.cursor()

    print("\n===== DEPARTMENT-WISE EMPLOYEE COUNT =====")

    cursor.execute("""
        SELECT department, COUNT(*)
        FROM employees
        GROUP BY department
    """)

    departments = cursor.fetchall()

    for department in departments:
        print("Department:", department[0])
        print("Total Employees:", department[1])
        print("------------------------")

    connection.close()
# FUNCTION 7: TOTAL EMPLOYEE COUNT

def total_employee_count():

    connection = sqlite3.connect("technova.db")
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM employees")

    total = cursor.fetchone()

    print("\n===== TOTAL EMPLOYEES =====")
    print("Total Employees:", total[0])

    connection.close()

# FUNCTION 8: AVERAGE SALARY

def average_salary():

    connection = sqlite3.connect("technova.db")
    cursor = connection.cursor()

    cursor.execute("SELECT AVG(salary) FROM employees")

    result = cursor.fetchone()

    print("\n===== AVERAGE EMPLOYEE SALARY =====")
    print("Average Salary:", round(result[0], 2))

    connection.close()


# FUNCTION 9: HIGHEST SALARY EMPLOYEE

def highest_salary_employee():

    connection = sqlite3.connect("technova.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT employee_id, employee_name, department, salary
        FROM employees
        ORDER BY salary DESC
        LIMIT 1
    """)

    employee = cursor.fetchone()

    print("\n===== HIGHEST SALARY EMPLOYEE =====")
    print("Employee ID:", employee[0])
    print("Name:", employee[1])
    print("Department:", employee[2])
    print("Salary:", employee[3])

    connection.close()
