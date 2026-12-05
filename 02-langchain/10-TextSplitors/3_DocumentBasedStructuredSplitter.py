
from langchain_text_splitters import RecursiveCharacterTextSplitter , Language




java_code = '''
// Employee.java
package com.example.employee;

public class Employee {

    private int employeeId;
    private String employeeName;
    private String email;
    private String department;
    private double salary;
    private String designation;
    private boolean active;

    public Employee() {
    }

    public Employee(int employeeId, String employeeName,
                    String email, String department,
                    double salary, String designation) {

        this.employeeId = employeeId;
        this.employeeName = employeeName;
        this.email = email;
        this.department = department;
        this.salary = salary;
        this.designation = designation;
        this.active = true;
    }

    public int getEmployeeId() {
        return employeeId;
    }

    public void setEmployeeId(int employeeId) {
        this.employeeId = employeeId;
    }

    public String getEmployeeName() {
        return employeeName;
    }

    public void setEmployeeName(String employeeName) {
        this.employeeName = employeeName;
    }

    public String getEmail() {
        return email;
    }

    public void setEmail(String email) {
        this.email = email;
    }

    public String getDepartment() {
        return department;
    }

    public void setDepartment(String department) {
        this.department = department;
    }

    public double getSalary() {
        return salary;
    }

    public void setSalary(double salary) {
        this.salary = salary;
    }

    public String getDesignation() {
        return designation;
    }

    public void setDesignation(String designation) {
        this.designation = designation;
    }

    public boolean isActive() {
        return active;
    }

    public void setActive(boolean active) {
        this.active = active;
    }

    public double calculateAnnualSalary() {
        return salary * 12;
    }

    public void displayEmployeeDetails() {
        System.out.println("Employee ID: " + employeeId);
        System.out.println("Employee Name: " + employeeName);
        System.out.println("Email: " + email);
        System.out.println("Department: " + department);
        System.out.println("Salary: " + salary);
        System.out.println("Designation: " + designation);
        System.out.println("Active: " + active);
    }
}

// PermanentEmployee.java
class PermanentEmployee extends Employee {

    private double bonus;
    private int paidLeaves;

    public PermanentEmployee(int employeeId, String employeeName,
                             String email, String department,
                             double salary, String designation,
                             double bonus, int paidLeaves) {

        super(employeeId, employeeName, email,
              department, salary, designation);

        this.bonus = bonus;
        this.paidLeaves = paidLeaves;
    }

    public double getBonus() {
        return bonus;
    }

    public void setBonus(double bonus) {
        this.bonus = bonus;
    }

    public int getPaidLeaves() {
        return paidLeaves;
    }

    public void setPaidLeaves(int paidLeaves) {
        this.paidLeaves = paidLeaves;
    }

    public double calculateTotalAnnualSalary() {
        return calculateAnnualSalary() + bonus;
    }

    @Override
    public void displayEmployeeDetails() {
        super.displayEmployeeDetails();
        System.out.println("Bonus: " + bonus);
        System.out.println("Paid Leaves: " + paidLeaves);
    }
}

// ContractEmployee.java
class ContractEmployee extends Employee {

    private int contractDuration;
    private double hourlyRate;
    private int workingHours;

    public ContractEmployee(int employeeId, String employeeName,
                            String email, String department,
                            double salary, String designation,
                            int contractDuration,
                            double hourlyRate, int workingHours) {

        super(employeeId, employeeName, email,
              department, salary, designation);

        this.contractDuration = contractDuration;
        this.hourlyRate = hourlyRate;
        this.workingHours = workingHours;
    }

    public double calculateMonthlyPayment() {
        return hourlyRate * workingHours;
    }

    public void displayContractDetails() {
        displayEmployeeDetails();
        System.out.println("Contract Duration: " + contractDuration);
        System.out.println("Hourly Rate: " + hourlyRate);
        System.out.println("Working Hours: " + workingHours);
        System.out.println("Monthly Payment: " + calculateMonthlyPayment());
    }
}

// EmployeeService.java
class EmployeeService {

    public void printEmployee(Employee employee) {
        employee.displayEmployeeDetails();
    }

    public double calculateSalary(Employee employee) {
        return employee.calculateAnnualSalary();
    }

    public boolean isHighSalary(Employee employee) {
        return employee.getSalary() > 50000;
    }
}

// Main.java
class Main {

    public static void main(String[] args) {

        PermanentEmployee emp1 = new PermanentEmployee(
            101, "Rahul Sharma", "rahul@gmail.com",
            "IT", 60000, "Software Developer",
            10000, 20
        );

        ContractEmployee emp2 = new ContractEmployee(
            102, "Amit Verma", "amit@gmail.com",
            "Finance", 40000, "Business Analyst",
            12, 500, 160
        );

        EmployeeService employeeService = new EmployeeService();

        System.out.println("Permanent Employee Details:");
        employeeService.printEmployee(emp1);

        System.out.println("\nContract Employee Details:");
        emp2.displayContractDetails();

        System.out.println("\nAnnual Salary: "
                + employeeService.calculateSalary(emp1));

        System.out.println("High Salary Employee: "
                + employeeService.isHighSalary(emp1));
    }
}


'''

python_code= '''

# employee.py

class Employee:

    def __init__(self, employee_id, employee_name, email,
                 department, salary, designation):

        self.employee_id = employee_id
        self.employee_name = employee_name
        self.email = email
        self.department = department
        self.salary = salary
        self.designation = designation
        self.active = True

    # Getters and Setters

    def get_employee_id(self):
        return self.employee_id

    def set_employee_id(self, employee_id):
        self.employee_id = employee_id

    def get_employee_name(self):
        return self.employee_name

    def set_employee_name(self, employee_name):
        self.employee_name = employee_name

    def get_salary(self):
        return self.salary

    def set_salary(self, salary):
        self.salary = salary

    def calculate_annual_salary(self):
        return self.salary * 12

    def display_employee_details(self):
        print("Employee ID:", self.employee_id)
        print("Employee Name:", self.employee_name)
        print("Email:", self.email)
        print("Department:", self.department)
        print("Salary:", self.salary)
        print("Designation:", self.designation)
        print("Active:", self.active)


# PermanentEmployee.py

class PermanentEmployee(Employee):

    def __init__(self, employee_id, employee_name, email,
                 department, salary, designation,
                 bonus, paid_leaves):

        super().__init__(
            employee_id, employee_name, email,
            department, salary, designation
        )

        self.bonus = bonus
        self.paid_leaves = paid_leaves

    def calculate_total_annual_salary(self):
        return self.calculate_annual_salary() + self.bonus

    def display_employee_details(self):
        super().display_employee_details()
        print("Bonus:", self.bonus)
        print("Paid Leaves:", self.paid_leaves)


# ContractEmployee.py

class ContractEmployee(Employee):

    def __init__(self, employee_id, employee_name, email,
                 department, salary, designation,
                 contract_duration, hourly_rate, working_hours):

        super().__init__(
            employee_id, employee_name, email,
            department, salary, designation
        )

        self.contract_duration = contract_duration
        self.hourly_rate = hourly_rate
        self.working_hours = working_hours

    def calculate_monthly_payment(self):
        return self.hourly_rate * self.working_hours

    def display_contract_details(self):
        self.display_employee_details()
        print("Contract Duration:", self.contract_duration)
        print("Hourly Rate:", self.hourly_rate)
        print("Working Hours:", self.working_hours)
        print("Monthly Payment:", self.calculate_monthly_payment())


# EmployeeService.py

class EmployeeService:

    def print_employee(self, employee):
        employee.display_employee_details()

    def calculate_salary(self, employee):
        return employee.calculate_annual_salary()

    def is_high_salary(self, employee):
        return employee.get_salary() > 50000


# main.py

def main():

    emp1 = PermanentEmployee(
        101, "Rahul Sharma", "rahul@gmail.com",
        "IT", 60000, "Software Developer",
        10000, 20
    )

    emp2 = ContractEmployee(
        102, "Amit Verma", "amit@gmail.com",
        "Finance", 40000, "Business Analyst",
        12, 500, 160
    )

    employee_service = EmployeeService()

    print("Permanent Employee Details:")
    employee_service.print_employee(emp1)

    print("\nContract Employee Details:")
    emp2.display_contract_details()

    print("\nAnnual Salary:",
          employee_service.calculate_salary(emp1))

    print("High Salary Employee:",
          employee_service.is_high_salary(emp1))


if __name__ == "__main__":
    main()

'''

splitter = RecursiveCharacterTextSplitter.from_language(

    # language=Language.JAVA,
    language=Language.PYTHON,
    chunk_size=500,
    chunk_overlap =10
)

# outData = splitter.split_text(java_code)
outData = splitter.split_text(python_code)

print(len(outData))
# print(outData)

for data in outData:
    print(data)
    print('..............................................................................')