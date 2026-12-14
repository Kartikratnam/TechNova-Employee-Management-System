
from function_practice import (
    search_employee,
    update_employee_salary,
    view_all_employees,
    add_employee,
    delete_employee,
    department_employee_count,
    total_employee_count,
    average_salary,
    highest_salary_employee
)

while True:
    print("\n===== TECHNOVA MENU =====")
    print("1. Search Employee")
    print("2. Update Salary")
    print("3. Exit")
    print("4. View All Employees")
    print("5. Add Employee")
    print("6. Delete Employee")
    print("7. Department-wise Employee Count")
    print("8. Total Employee Count")
    print("9. Average Employee Salary")
    print("10. Highest Salary Employee")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        search_employee()

    elif choice == "2":
        update_employee_salary()

    elif choice == "3":
        print("Thank You! Program Closed.")
        break

    elif choice == "4":
        view_all_employees()

    elif choice == "5":
        add_employee()

    elif choice == "6":
        delete_employee()

    elif choice == "7":
        department_employee_count()

    elif choice == "8":
        total_employee_count()

    elif choice == "9":
        average_salary()
    elif choice == "10":
        highest_salary_employee()

    else:
        print("Invalid Choice! Try Again.")
