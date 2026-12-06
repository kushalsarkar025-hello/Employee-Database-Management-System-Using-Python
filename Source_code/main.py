
import sqlite3
import csv

# Name of the database file
DB_FILE = "Employee's Data-Base"

# Establish connection with the SQLite database
conn = sqlite3.connect(DB_FILE)
cur = conn.cursor()

# Create the employees table if it does not already exist
cur.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_code     TEXT PRIMARY KEY,
    name         TEXT NOT NULL,
    designation  TEXT,
    department   TEXT,
    phone        TEXT,
    email        TEXT,
    address      TEXT,
    date_joined  TEXT,
    salary       REAL
)""")
conn.commit()

# List of all column names in the employees table
COLS = ["emp_code", "name", "designation", "department",
        "phone", "email", "address", "date_joined", "salary"]


# Function to display employee records in a formatted table
def show(rows):
    # Check whether any records are available
    if not rows:
        print("No records found.")
        return

    # Display table headings
    print("-" * 110)
    print(f"{'Code':<8}{'Name':<18}{'Designation':<16}{'Dept':<12}"
          f"{'Phone':<13}{'Email':<22}{'Joined':<11}{'Salary':>8}")
    print("-" * 110)

    # Display each employee record
    for r in rows:
        print(f"{r[0]:<8}{r[1]:<18}{r[2]:<16}{r[3]:<12}"
              f"{r[4]:<13}{r[5]:<22}{r[7]:<11}{r[8]:>8.2f}")
    print("-" * 110)


# Function to add a new employee record
def add_employee():
    # Accept employee details from the user
    data = [input("Employee code : "), input("Name          : "),
            input("Designation   : "), input("Department    : "),
            input("Phone         : "), input("Email         : "),
            input("Address       : "), input("Date joined (YYYY-MM-DD): ")]
    try:
        # Accept salary and convert it into a floating-point number
        data.append(float(input("Salary        : ")))

        # Insert employee details into the database
        cur.execute("INSERT INTO employees VALUES (?,?,?,?,?,?,?,?,?)", data)
        conn.commit()
        print("Record added.")

    # Handle invalid salary input
    except ValueError:
        print("Invalid salary.")

    # Handle duplicate employee codes
    except sqlite3.IntegrityError:
        print("Employee code already exists.")


# Function to display all employee records
def view_all():
    # Retrieve all employees in ascending order of employee code
    cur.execute("SELECT * FROM employees ORDER BY emp_code")
    show(cur.fetchall())


# Function to search for an employee using code or name
def search():
    key = input("Enter code or name to search: ")

    # Use parameterized query to search safely
    # LIKE allows partial matching of employee names
    cur.execute("SELECT * FROM employees WHERE emp_code = ? OR name LIKE ?",
                (key, f"%{key}%"))

    # Display the matching records
    show(cur.fetchall())


# Function to update an existing employee record
def update():
    # Accept the employee code whose details need to be updated
    code = input("Employee code to update: ")

    # Ask the user to select the field that needs updating
    field = input(f"Field to update {COLS[1:]}: ")

    # Check whether the entered field name is valid
    if field not in COLS[1:]:
        print("Invalid field.")
        return

    # Accept the new value for the selected field
    value = input("New value: ")

    # Convert salary into a floating-point number
    if field == "salary":
        try:
            value = float(value)
        except ValueError:
            print("Invalid salary.")
            return

    # Update the selected field for the specified employee
    cur.execute(f"UPDATE employees SET {field} = ? WHERE emp_code = ?",
                (value, code))
    conn.commit()

    # Display the result of the update operation
    print("Updated." if cur.rowcount else "Employee not found.")


# Function to delete an employee record
def delete():
    # Accept the employee code to be deleted
    code = input("Employee code to delete: ")

    # Delete the employee record matching the given code
    cur.execute("DELETE FROM employees WHERE emp_code = ?", (code,))
    conn.commit()

    # Display whether the deletion was successful
    print("Deleted." if cur.rowcount else "Employee not found.")


# Function to export all employee records into a CSV file
def export_csv():
    import os

    # Specify the output folder location
    output_folder = r"C:\Employee_DBMS\Output_directory"

    # Create output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)

    # Define the complete CSV file path
    output_file = os.path.join(output_folder, "employees.csv")
    # Retrieve all employee records from the database
    cur.execute("SELECT * FROM employees")

    # Open the CSV file in write mode
    # newline="" prevents unwanted blank lines in the CSV file
    with open(output_file, "w", newline="", encoding="utf-8") as f:

        # Create a CSV writer object
        w = csv.writer(f)

        # Write column headings in the first row
        w.writerow(COLS)

        # Write all employee records into the CSV file
        w.writerows(cur.fetchall())

    print("Exported successfully to : {Output_Directory}")


# Menu displayed to the user
MENU = """
===== EMPLOYEE DATABASE =====
1. Add employee
2. View all employees
3. Search employee
4. Update employee
5. Delete employee
6. Export to CSV
7. Exit"""

# Dictionary that connects menu choices with their respective functions
actions = {"1": add_employee, "2": view_all, "3": search,
           "4": update, "5": delete, "6": export_csv}

# Infinite loop to repeatedly display the menu
while True:
    print(MENU)

    # Accept the user's menu choice
    choice = input("Choice: ").strip()

    # Exit the loop when the user selects option 7
    if choice == "7":
        break

    # Execute the selected function
    # If the choice is invalid, display an error message
    actions.get(choice, lambda: print("Invalid choice."))()

# Close the database connection after completing operations
conn.close()

# Display the exit message
print("Goodbye!")
