# TechNova Employee Management System

A Python-based Employee Management System built using **Streamlit, SQLite, and Pandas**.

This application helps manage employee records, monitor salary information, and analyze department-wise employee data through an interactive dashboard.

## Project Overview

The TechNova Employee Management System simplifies employee record management through a web-based dashboard.

It supports employee registration, searching, updating, editing, deleting, and generating reports.

## Features

- **Dashboard:** Total employees, departments, average salary, and highest salary.
- **Employee Directory:** View all employee records.
- **Search & Filter:** Search employees by name or ID and filter by department.
- **Add Employee:** Register new employees.
- **Update Salary:** Modify employee salaries.
- **Edit Employee Details:** Update employee name, age, and department.
- **Delete Employee:** Remove employee records.
- **Reports & Analytics:** Department-wise salary reports and average salary analysis.
- **Salary Distribution:** Analyze employees across salary ranges.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application programming |
| Streamlit | Web dashboard |
| SQLite | Database management |
| Pandas | Data handling and analysis |
| SQL | Database queries and reports |

## Project Structure

```text
TechNova_Employee_Management/
|
|-- app.py
|-- dashboad_app.py
|-- function_practice.py
|-- menu_practice.py
|-- python_sql_practice.py
|-- technova.db
|-- technova_backup_before_testing.db.db
|-- README.md
```

## Installation

### 1. Install Python

Install Python on your computer.

### 2. Install Required Libraries

```bash
py -m pip install streamlit pandas
```

### 3. Run the Application

```bash
py -m streamlit run app.py
```

The application will open in your default web browser.

## Database

This project uses SQLite to store employee information.

The employees table contains:

- Employee ID
- Employee Name
- Age
- Department
- Salary

## Project Testing

The application was tested for:

- Dashboard metrics
- Employee directory and search
- Department filtering
- Add, update, edit, and delete operations
- Department-wise salary reports
- Salary distribution reports
- Database backup verification

## Learning Outcomes

Through this project, I practiced:

- Python fundamentals and functions
- SQLite database connectivity
- SQL CRUD operations
- SQL aggregation and filtering
- Streamlit dashboard development
- Pandas data handling
- Application testing and debugging

## Project Status

**Local Development and Testing Completed**

This project was developed as a practical Python learning project.