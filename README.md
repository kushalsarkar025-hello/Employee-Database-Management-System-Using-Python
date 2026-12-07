# Employee-Database-Management-System-Using-Python
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Data%20Export-CSV-green" />
  <img src="https://img.shields.io/badge/Project-Python%20Mini%20Project-orange" />
</p>

<p align="center">
  <b>A Menu-Driven Employee Record Management Application</b>
  <br>
  Developed using Python, SQLite3 and CSV
</p>

## Python Mini Project

| **Field** | **Details** |
|---|---|
| **Department:** | Electrical Engineering |
| **Institute:** | Dr. B. C. Roy Engineering College, Durgapur |
| **Laboratory:** | Python Programming Laboratory | 
| **Laboratory Code:** | EE - 394 |
| **Lab Instructor:** | Dr. Kingsuk Majumdar, Ph.D. (Engg.)  |
| **STA:** | Mr. Rathin Roy |


## Team Members
| **Sl. No.** | **Student Name** | **University Roll Number** | **Dept.** |
|---:|---|---|---|
| **1** | Kushal Sarkar | 120016254019 | **EE** |
| **2** | Nayan Ghosh | 120016254020 | **EE** |
| **3** | Nilay Dey | 120016254021 | **EE** |
| **4** | Pawan Kumar | 120016254022 | **EE** |
| **5** | Pritish Ghosh | 120016254023 | **EE** |

## 📌Project Description

The Employee Database Management System is a menu-driven Python application for storing and managing employee information. It uses SQLite for persistent local storage and the CSV module to export employee records.

The application supports adding, viewing, searching, updating and deleting employee records, as well as exporting all records to a CSV file.

## 🔗Problem Statement

Maintaining employee details manually can make it difficult to organise, retrieve, modify and preserve records consistently. This project provides a simple console-based application that stores employee details in an SQLite database and provides basic record-management operations.


## ⚙️Algorithm

**STEP-1:** Import the required modules: `sqlite3` and `csv`.

**STEP-2:** Connect to the `employees.db` database (SQLite creates the database if it does not exist).

**STEP-3:** Create the `employees` table if it does not already exist.

**STEP-4:** Display the main menu with the following options:

1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Export to CSV
7. Exit

**STEP-5:** Read the user's choice.

**STEP-6:** Call the corresponding function based on the selected choice (1–6).

**STEP-7:** Repeat the menu until the user selects option 7 (Exit).

**STEP-8:** Close the database connection and display the exit message.

## 📂Project Directory Structure

```text
Employee-Database-Management-System/
├── README.md
├── Source_code/
│   └── main.py
│
├── output/
│   └── employees.csv             # generated after CSV export
│
│
├── screenshots/
│   └── Main menu.png
│   └── Adding an employee.png
│   └── Viewing all employees.png
│   └── Searching for an employee.png
│   └── Updating an employee.png
│   └── Deleting an employee.png
│   └── Exporting to CSV.png 
│
│
├── docs/
│    └── Project_Report.pdf
└── LICENSE    
```

- The database file `employees.db` and exported file `employees.csv` are created in the program's current working directory by the supplied code.
- If the program is executed from the repository root, both files will be generated in the root directory unless the file paths are modified in the source code.

## Software Requirements and Dependencies

- Python 3.x. **Record the exact version used for testing before submission** (`python --version`).
- Python standard-library modules: `sqlite3` and `csv`.
- SQLite database support provided by Python's `sqlite3` module.
- No third-party Python packages are required by the supplied source code.

## Installation and Execution

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the repository directory.
4. Check the Python installation:

   ```bash
   python --version
   ```

5. Run the program:

   ```bash
   python src/main.py
   ```

   On some systems, use `python3 src/main.py`.

6. Select a menu option and follow the prompts. Select option `7` to exit.

No `pip install` command is required for the supplied program because it uses only Python standard-library modules.

## Installation and Execution

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the repository directory.
4. Check the Python installation:

   ```bash
   python --version
   ```

5. Run the program:

   ```bash
   python src/main.py
   ```

6. Select a menu option and follow the prompts. Select option `7` to exit.

No `pip install` command is required for the supplied program because it uses only Python standard-library modules.

 
## Main Functions

| Function / Component | Purpose |
|---|---|
| Database setup | Connects to SQLite and creates the employee table |
| `show(rows)` | Displays employee records in a formatted table |
| `add_employee()` | Accepts and inserts a new employee record |
| `view_all()` | Retrieves and displays all employee records |
| `search()` | Searches by exact employee code or partial name |
| `update()` | Updates a selected employee field |
| `delete()` | Deletes a record using employee code |
| `export_csv()` | Exports all records to `employees.csv` |
| Main menu loop | Routes menu choices to the corresponding functions |

## Sample Output Screenshots

Add genuine screenshots captured while running the application. Suggested screenshots:

### 1. Main menu

![Main Menu](Screenshots/1.%20Main%20Menu.png)

The Main Menu provides a simple, text-based interface for interacting with the Employee Database Management System. It displays seven options: Add Employee, View All Employees, Search Employee, Update Employee, Delete Employee, Export to CSV, and Exit. Users can select an operation by entering the corresponding number. This menu serves as the central navigation point for all application functionalities.

### 2. Adding an employee

![Adding an Employee](Screenshots/2.%20Adding%20an%20employee.png)

This page demonstrates the Employee Database Management System's main menu. It displays the existing employee records with their details, including name, designation, department, contact information, joining date, and salary. A new employee record is added successfully with employee code EE006. The updated employee list confirms that the new record has been stored.

### 3. Viewing all employees

![Viewing all employees](Screenshots/3.%20Viewing%20all%20employees.png)

It demonstrates the View All Employees feature of the system. By selecting option 2 from the main menu, the system displays all available employee records. The information is presented in a structured tabular format. This feature helps users access and review employee information easily.

### 4. Search an employee

![Search an employee](Screenshots/4.%20Search%20an%20employee.png)

It demostrates the Search Employee functionality. The user selects option 3 and enters employee code EE005 to search for a particular employee. The system successfully retrieves the matching record of Karan Mehta. It displays the employee's details in a clear tabular format.

### 5. Updating an employee

![Updating an employee](Screenshots/5.%20Updating%20an%20employee.png)

The user selects option 4 and enters employee code EE003 to modify the employee's salary. The new salary value of 55000 is entered, and the system confirms that the record has been updated successfully. The updated employee list verifies the changes.

### 6. Deleting an employee

![Deleting an employee](Screenshots/6.%20Deleting%20an%20employee.png)

A new employee, Neha Verma, is added successfully with employee code EE004. After that, the user selects option 5 and enters the employee code EE004 to delete the record. The system confirms successful deletion and displays the updated employee list.

### 7. Exported CSV

![Exported CSV](Screenshots/7.%20Exported%20CSV.png)

Here we have demostrated the Export to CSV functionality of the Employee Database Management System. The employee records are exported into a CSV file successfully. The exported file is opened in Microsoft Excel, where all employee details are displayed in separate columns. This feature makes employee data easy to view, organize, and manage

## Individual Contribution of Team Members

The Employee Database Management System was developed collaboratively by five team members. Each member was assigned specific responsibilities to ensure the successful completion of the project.

| **S. No.** | **Name** | **Contribution** |
|:---:|:---|:---|
| **1** | Kushal Sarkar | Tested all program functionalities, checked invalid inputs and duplicate employee codes, verified CSV export, identified and reported errors, and prepared the project documentation and README file. |
| **2** | Nayan Ghosh | Created the SQLite database, designed the `employees` table, defined the required fields, and established the database connection using Python's `sqlite3` module. |
| **3** | Nilay Dey | Developed the employee record insertion functionality and implemented the features for adding and viewing employee records, including basic input validation. |
| **4** | Pawan Kumar | Implemented employee search, update, and delete functionalities using SQL queries and ensured proper handling of employee records. |
| **5** | Pritish Ghosh | Developed the CSV export functionality, implemented the main menu system, and integrated the different modules of the application. |

All five members contributed to the development of the Employee Database Management System through database design, programming, integration, testing, and documentation. Their combined efforts helped ensure the successful completion of the project.

## Testing and Validation

The Employee Database Management System was tested using various test cases to validate its functionality, input handling, database operations, and CSV export feature. Both valid and invalid inputs were considered during testing to identify successful operations and possible limitations.

| **Sl. No.** | **Test Case / Input** | **Expected Output** | **Actual Output** | **Status** |
|:---:|---|---|---|:---:|
| 1 | Add a new employee with a unique code and numeric salary | `Record added.` | `Record added.` | Pass |
| 2 | Add an employee with an already existing employee code | `Employee code already exists.` | `Employee code already exists.` | Pass |
| 3 | Enter a non-numeric salary while adding an employee | `Invalid salary.` | `Invalid salary.` | Pass |
| 4 | View all employee records when records are available | Displays all employee records in tabular format | Employee records displayed successfully | Pass |
| 5 | View all employee records when the database is empty | `No records found.` | `No records found.` | Pass |
| 6 | Search for an employee using a valid employee code | Displays the matching employee record | Matching employee record displayed | Pass |
| 7 | Search for an employee using a full or partial name | Displays matching employee records | Matching employee records displayed | Pass |
| 8 | Search using a non-existing employee code or name | `No records found.` | `No records found.` | Pass |
| 9 | Update an existing employee's name | `Updated.` | `Updated.` | Pass |
| 10 | Update an employee's department or designation | `Updated.` | `Updated.` | Pass |
| 11 | Update an employee using an invalid field name | `Invalid field.` | `Invalid field.` | Pass |
| 12 | Update an employee's salary with a non-numeric value | `Invalid salary.` | `Invalid salary.` | Pass |
| 13 | Update a non-existing employee code | `Employee not found.` | `Employee not found.` | Pass |
| 14 | Delete an existing employee record | `Deleted.` | `Deleted.` | Pass |
| 15 | Delete a non-existing employee record | `Employee not found.` | `Employee not found.` | Pass |
| 16 | Select an invalid menu option | `Invalid choice.` | `Invalid choice.` | Pass |
| 17 | Select menu option 7 to exit the application | `Goodbye!` | `Goodbye!` | Pass |
| 18 | Enter an empty employee name while adding a record | Program should reject the empty name | Record may be added with an empty name | Fail |
| 19 | Enter an invalid date format (e.g., `15/12/2025`) | Program should reject the invalid date format | Record is accepted without date validation | Fail |
| 20 | Enter a negative salary while adding an employee | Program should reject negative salary values | Negative salary is accepted | Fail |
| 21 | Enter an invalid email address | Program should display an invalid email message | Invalid email address is accepted | Fail |
| 22 | Enter an empty employee code | Program should reject the empty employee code | Empty employee code may be accepted | Fail |
| 23 | Check the CSV export success message | Should display the actual output file path | Displays `Exported successfully to : {Output_Directory}` literally | Fail |
| 24 | View employee records and check the address field | Address should be displayed with other employee details | Address is stored but not displayed | Fail |

## Testing Summary


| **Sl. No.** | **Testing Category**     | **Total Test Cases** |      **Status**      | **Remarks**                                               |
| :---------: | ------------------------ | :------------------: | :------------------: | --------------------------------------------------------- |
|      1      | Functional Testing       |          17          |         Pass         | Core operations work as expected.                         |
|      2      | Input Validation Testing |           5          |         Fail         | Additional input validation is required.                  |
|      3      | Output Verification      |           2          |         Fail         | CSV success message and address display need improvement. |
 
<text weight="medium" color="success">✓ Passed: 17 test cases (70.83%)</text>

<text weight="medium" color="danger">✗ Failed: 7 test cases (29.17%)</text>

Total Test Cases: 24

### Testing Conclusion

The testing and validation process covered all major operations of the Employee Database Management System. Most core functionalities, including adding, viewing, searching, updating, and deleting employee records, work according to the implemented logic.

However, certain limitations were identified, such as the absence of email and date validation, acceptance of negative salary values, and minor issues in CSV export messaging and employee record display.

These observations provide opportunities for further improvement and enhancement of the application.

## Limitations

- The application uses a command-line interface rather than a graphical interface.
- Input validation is limited; phone number, email address and date format are not comprehensively validated.
- The application does not provide user authentication or role-based access.
- The displayed employee table omits the address field.
- The database and CSV file use relative paths based on the current working directory.
- The application is designed as a basic local project and does not implement multi-user access management.

## Future Scope

- Wants to generatena graphical user interface.
- Add login and role-based access.
- Add sorting and filtering options.
- Add database backup and restore features.
- Improve reporting and CSV export options.

## References

- Alshammari, A. et al. (2026). Employee Database Management System Research Paper. International Journal of Computer Applications (IJCA), Vol. 187, No. 125. Available at: https://www.ijcaonline.org/archives/volume187/number125/alshammari-ijca-2026-c99fe98d9418.pdf

- Python Software Foundation. sqlite3 — DB-API 2.0 interface for SQLite databases. Python 3 Documentation. Available at: https://docs.python.org/3/library/sqlite3.html

- Python Software Foundation. csv — CSV File Reading and Writing. Python 3 Documentation. Available at: https://docs.python.org/3/library/csv.html

- McAdams, M. Using CSV Files in Python. Python Advanced Web Apps Documentation (Read the Docs). Available at: https://python-adv-web-apps.readthedocs.io/en/latest/csv.html

- Schafer, C. (2017, April 18). Python SQLite Tutorial: Complete Overview - Creating a Database, Table, and Running Queries [Video]. YouTube. Available at: https://youtu.be/pd-0G0MigUA

- Mohit Decodes. (2025, July 13). Student Management System using Python & SQLite Database | Full CRUD App [Video]. YouTube. Available at: https://youtu.be/0EH9R0pwLKs


## ACKNOWLEDGEMENT

We would like to express our sincere gratitude to our Lab Instructor, Dr. Kingsuk Majumdar, Ph.D. (Engg.), STA : Mr. Rathin Roy and the Department of Electrical Engineering, Dr. B. C. Roy Engineering College, Durgapur for their valuable guidance and support throughout the completion of our Python Mini Project, “Employee Database Management System Using Python.”
Finally, we would like to thank everyone who directly or indirectly contributed to the successful completion of this project.

## Conclusion

The project demonstrates how Python can be used with SQLite to build a basic employee-record management application. It combines user input, functions, conditional logic, exception handling, SQL operations and CSV file handling. The project provides practical experience in database connectivity and structured programming.

<br></br>
<p align="center">
  ⭐ <b>Thank you </b> ⭐
   <br></br>
  <br>
<b>| Department of Electrical Engineering | Dr. B. C. Roy Engineering College, Durgapur | Employee Database Management System | © 2026  |</b>
</p>


