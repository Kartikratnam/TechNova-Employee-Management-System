import streamlit as st
import sqlite3
import pandas as pd

# 1. Page Configuration
st.set_page_config(
    page_title="TechNova Employee Management",
    page_icon="🏢",
    layout="wide"
)

# 2. Dashboard Title
st.title("🏢 TechNova Employee Management System")
st.subheader("Employee Management Dashboard")

# 3. Database Connection
from pathlib import Path

database_path = Path(__file__).resolve().parent / "technova.db"

connection = sqlite3.connect(database_path)
cursor = connection.cursor()

# 4. Dashboard Analytics
cursor.execute("SELECT COUNT(*) FROM employees")
total_employees = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(DISTINCT department) FROM employees")
total_departments = cursor.fetchone()[0]

cursor.execute("SELECT AVG(salary) FROM employees")
average_salary = cursor.fetchone()[0] or 0

cursor.execute("SELECT MAX(salary) FROM employees")
highest_salary = cursor.fetchone()[0] or 0

# 5. Display Dashboard Metrics
st.success("Database Connected Successfully!")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Employees", total_employees)
col2.metric("Departments", total_departments)
col3.metric("Average Salary", f"₹{average_salary:,.2f}")
col4.metric("Highest Salary", f"₹{highest_salary:,.2f}")

# 6. Department-wise Employee Analysis
st.subheader("Department-wise Employee Distribution")

cursor.execute("""
    SELECT department, COUNT(*)
    FROM employees
    GROUP BY department
    ORDER BY department
""")

department_data = cursor.fetchall()

departments = [row[0] for row in department_data]
employee_counts = [row[1] for row in department_data]

st.bar_chart(
    data={
        "Department": departments,
        "Employees": employee_counts
    },
    x="Department",
    y="Employees"
)

# 7. Employee Search + Department Filter

st.subheader("🔎 Search & Filter Employees")

col1, col2 = st.columns(2)

with col1:
    selected_department = st.selectbox(
        "Select Department",
        ["All Departments", "IT", "HR", "Finance", "Sales", "Marketing"]
    )

with col2:
    search_name = st.text_input(
        "Search by Employee Name or ID",
        placeholder="Enter name or employee ID"
    )

# Build SQL Query
query = """
    SELECT employee_id, employee_name, age, department, salary
    FROM employees
    WHERE 1=1
"""

parameters = []

# Department Filter
if selected_department != "All Departments":
    query += " AND department = ?"
    parameters.append(selected_department)

# Employee Search
if search_name.strip():
    query += """
        AND (
            employee_name LIKE ?
            OR employee_id LIKE ?
        )
    """
    search_value = "%" + search_name.strip() + "%"
    parameters.extend([search_value, search_value])

# Sort Records
query += " ORDER BY employee_id"

# Execute SQL
cursor.execute(query, parameters)
employee_records = cursor.fetchall()


employee_df = pd.DataFrame(
    employee_records,
    columns=[
        "Employee ID",
        "Employee Name",
        "Age",
        "Department",
        "Salary (₹)"
    ]
)

# Display Employee Directory
st.subheader("Employee Directory")

st.dataframe(
    employee_df,
    width="stretch",
    hide_index=True,
    column_config={
        "Salary (₹)": st.column_config.NumberColumn(
            "Salary (₹)",
            format="₹%.2f"
        )
    }
)

st.caption(
    f"Total Employee Records: {len(employee_records)}"
)


# 10. New Employee Registration
st.subheader("➕ Add New Employee")

with st.form("add_employee_form"):

    new_id = st.text_input("Employee ID")
    new_name = st.text_input("Employee Name")
    new_age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        step=1
    )

    new_department = st.selectbox(
        "Department",
        ["IT", "HR", "Finance", "Sales", "Marketing"]
    )

    new_salary = st.number_input(
        "Salary",
        min_value=0.0,
        step=1000.0
    )

    submit = st.form_submit_button("Add Employee")

    if submit:

        if not new_id.strip() or not new_name.strip():
            st.error("Employee ID and Name are required!")

        else:
            cursor.execute(
                "SELECT employee_id FROM employees WHERE employee_id = ?",
                (new_id.strip(),)
            )

            existing_employee = cursor.fetchone()

            if existing_employee:
                st.error("Employee ID Already Exists!")

            else:
                cursor.execute("""
                    INSERT INTO employees
                    (employee_id, employee_name, age, department, salary)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    new_id.strip(),
                    new_name.strip(),
                    new_age,
                    new_department,
                    new_salary
                ))

                connection.commit()
                st.success("Employee Added Successfully!")
                st.rerun()

# 11. Update Employee Salary
st.subheader("💰 Update Employee Salary")

with st.form("update_salary_form"):

    update_id = st.text_input("Enter Employee ID to Update")

    updated_salary = st.number_input(
        "Enter New Salary (₹)",
        min_value=0.0,
        step=1000.0
    )

    update_submit = st.form_submit_button("Update Salary")

    if update_submit:

        if not update_id.strip():
            st.error("Please Enter Employee ID!")

        elif updated_salary <= 0:
            st.error("Please Enter a Valid Salary!")

        else:
            cursor.execute(
                "SELECT employee_id FROM employees WHERE employee_id = ?",
                (update_id.strip(),)
            )

            employee = cursor.fetchone()

            if employee:

                cursor.execute("""
                    UPDATE employees
                    SET salary = ?
                    WHERE employee_id = ?
                """, (
                    updated_salary,
                    update_id.strip()
                ))

                connection.commit()

                st.success("Employee Salary Updated Successfully!")

                st.rerun()

            else:
                st.error("Employee Not Found!")

# 12. Edit Employee Details

st.subheader("✏️ Edit Employee Details")

edit_id = st.text_input(
    "Enter Employee ID to Edit",
    key="edit_employee_id"
)

if st.button("Load Employee Details", key="load_employee"):

    if not edit_id.strip():
        st.warning("Please Enter Employee ID!")

    else:
        cursor.execute("""
            SELECT employee_name, age, department
            FROM employees
            WHERE employee_id = ?
        """, (edit_id.strip(),))

        employee = cursor.fetchone()

        if employee:
            st.session_state["edit_employee"] = {
                "employee_id": edit_id.strip(),
                "name": employee[0],
                "age": employee[1],
                "department": employee[2]
            }
            st.success("Employee Details Loaded!")
        else:
            st.error("Employee Not Found!")

# Show Editing Form
if "edit_employee" in st.session_state:

    employee = st.session_state["edit_employee"]

    with st.form("edit_employee_form"):

        edited_name = st.text_input(
            "Employee Name",
            value=employee["name"]
        )

        edited_age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=int(employee["age"])
        )

        departments = [
            "IT", "HR", "Finance", "Sales", "Marketing"
        ]

        edited_department = st.selectbox(
            "Department",
            departments,
            index=departments.index(employee["department"])
            if employee["department"] in departments else 0
        )

        save_changes = st.form_submit_button("Save Changes")

        if save_changes:

            if not edited_name.strip():
                st.error("Employee Name is required!")

            else:
                cursor.execute("""
                    UPDATE employees
                    SET employee_name = ?,
                        age = ?,
                        department = ?
                    WHERE employee_id = ?
                """, (
                    edited_name.strip(),
                    edited_age,
                    edited_department,
                    employee["employee_id"]
                ))

                connection.commit()

                del st.session_state["edit_employee"]

                st.success("Employee Details Updated Successfully!")

                st.rerun()


# 12. Delete Employee

st.subheader("🗑️ Delete Employee")

delete_id = st.text_input("Enter Employee ID to Delete")
confirm_delete = st.checkbox(
    "I confirm that I want to delete this employee"
)
if st.button("Delete Employee", key="delete_employee"):

    if not delete_id.strip():
        st.error("Please Enter Employee ID!")

    elif not confirm_delete:
        st.warning("Please confirm before deleting!")

    else:
        cursor.execute(
            "SELECT employee_id FROM employees WHERE employee_id = ?",
            (delete_id.strip(),)
        )

        employee = cursor.fetchone()

        if employee:
            cursor.execute(
                "DELETE FROM employees WHERE employee_id = ?",
                (delete_id.strip(),)
            )

            connection.commit()

            st.success("Employee Deleted Successfully!")

            st.rerun()

        else:
            st.error("Employee Not Found!")

# 13. Reports & Analytics

st.header("📊 Reports & Analytics")

st.subheader("Department-wise Salary Report")

cursor.execute("""
    SELECT
        department,
        COUNT(*) AS total_employees,
        ROUND(AVG(salary), 2) AS average_salary,
        MAX(salary) AS highest_salary
    FROM employees
    GROUP BY department
    ORDER BY department
""")

report_data = cursor.fetchall()

# Display Report Table
report_table = []

for row in report_data:
    report_table.append({
        "Department": row[0],
        "Total Employees": row[1],
        "Average Salary (₹)": row[2],
        "Highest Salary (₹)": row[3]
    })

st.dataframe(
    report_table,
    width="stretch",
    hide_index=True
)

# Average Salary Chart
st.subheader("Department-wise Average Salary")

departments = [row[0] for row in report_data]
average_salaries = [row[2] for row in report_data]

st.bar_chart(
    data={
        "Department": departments,
        "Average Salary (₹)": average_salaries
    },
    x="Department",
    y="Average Salary (₹)"
)


# 14. Salary Distribution Report

st.header("💰 Salary Distribution Report")

cursor.execute("""
    SELECT
        CASE
            WHEN salary < 30000 THEN '₹20,000 - ₹29,999'
            WHEN salary < 40000 THEN '₹30,000 - ₹39,999'
            WHEN salary < 50000 THEN '₹40,000 - ₹49,999'
            ELSE '₹50,000 and Above'
        END AS salary_range,
        COUNT(*) AS total_employees
    FROM employees
    GROUP BY salary_range
    ORDER BY
        CASE
            WHEN MIN(salary) < 30000 THEN 1
            WHEN MIN(salary) < 40000 THEN 2
            WHEN MIN(salary) < 50000 THEN 3
            ELSE 4
        END
""")

salary_data = cursor.fetchall()



salary_df = pd.DataFrame(
    salary_data,
    columns=["Salary Range", "Number of Employees"]
)

st.subheader("Employees by Salary Range")

st.bar_chart(
    salary_df,
    x="Salary Range",
    y="Number of Employees"
)

st.dataframe(
    salary_df,
    width="stretch",
    hide_index=True
)


connection.close()
