"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : seed_data.py

Description:
    Populates the SQLite database with realistic sample data.

Author  : Rajas Pachipulusu
===============================================================================
"""

import random
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

# =============================================================================
# Configuration
# =============================================================================

DATABASE_PATH = Path(__file__).parent / "company.db"

NUMBER_OF_EMPLOYEES = 300
NUMBER_OF_CLIENTS = 50
NUMBER_OF_PROJECTS = 100
NUMBER_OF_CERTIFICATIONS = 500
NUMBER_OF_PROJECT_ASSIGNMENTS = 600

# =============================================================================
# Static Data
# =============================================================================

DEPARTMENTS = [
    ("Engineering", "Bangalore", 5000000, "Rajesh Kumar"),
    ("Human Resources", "Hyderabad", 1500000, "Anita Sharma"),
    ("Finance", "Mumbai", 4000000, "Rakesh Verma"),
    ("Sales", "Delhi", 4500000, "Sunil Gupta"),
    ("Marketing", "Pune", 3000000, "Priya Nair"),
    ("Cloud", "Bangalore", 6000000, "Vijay Rao"),
    ("AI Research", "Bangalore", 8000000, "Srinivas Reddy"),
    ("Security", "Chennai", 3500000, "Arun Menon"),
    ("Operations", "Hyderabad", 2500000, "Harsha Patel"),
    ("Customer Success", "Noida", 2000000, "Neha Kapoor")
]

FIRST_NAMES = [
    "Amit","Rahul","Rohit","Kiran","Ajay","Suresh","Vivek","Tarun",
    "Harish","Anand","Anjali","Priya","Deepa","Sneha","Lakshmi",
    "Neha","Pooja","Swathi","Bhavana","Meera","Ritu","Karthik",
    "Arjun","Abhishek","Nikhil","Varun","Akash","Gopal","Sanjay"
]

LAST_NAMES = [
    "Sharma","Verma","Reddy","Patel","Nair","Gupta","Rao",
    "Singh","Kumar","Joshi","Iyer","Menon","Shetty","Rana",
    "Mishra","Das","Yadav","Bose","Kulkarni","Jain"
]

DESIGNATIONS = [
    "Software Engineer",
    "Senior Software Engineer",
    "Lead Engineer",
    "Manager",
    "Architect",
    "Data Engineer",
    "Cloud Engineer",
    "DevOps Engineer",
    "QA Engineer",
    "Business Analyst",
    "Data Scientist",
    "AI Engineer"
]

CITIES = [
    "Bangalore",
    "Hyderabad",
    "Chennai",
    "Pune",
    "Mumbai",
    "Delhi",
    "Noida"
]

COUNTRY = "India"

CLIENT_INDUSTRIES = [
    "Banking",
    "Healthcare",
    "Retail",
    "Telecom",
    "Insurance",
    "Manufacturing",
    "Technology"
]

TECHNOLOGIES = [
    "Python",
    "Java",
    ".NET",
    "Azure",
    "AWS",
    "Terraform",
    "Kubernetes",
    "React",
    "Angular",
    "NodeJS",
    "Power BI",
    "SQL"
]

SKILLS = [
    ("Python","Programming"),
    ("Java","Programming"),
    ("SQL","Database"),
    ("Azure","Cloud"),
    ("AWS","Cloud"),
    ("Docker","DevOps"),
    ("Kubernetes","DevOps"),
    ("Terraform","DevOps"),
    ("Power BI","Analytics"),
    ("Spark","Big Data"),
    ("Kafka","Streaming"),
    ("React","Frontend"),
    ("Angular","Frontend"),
    ("NodeJS","Backend"),
    ("ElasticSearch","Search"),
    ("Pandas","Python"),
    ("NumPy","Python"),
    ("Git","Version Control"),
    ("Linux","Operating System"),
    ("Machine Learning","AI")
]


# =============================================================================
# Helper Functions
# =============================================================================

def random_date(start_year=2018):
    """
    Returns a random date between start_year and today.
    """

    start = datetime(start_year,1,1)
    end = datetime.now()

    delta = end - start

    random_days = random.randint(0, delta.days)

    return (start + timedelta(days=random_days)).strftime("%Y-%m-%d")


def random_salary():

    return random.randint(40000,220000)


def random_email(first,last,index):

    return f"{first.lower()}.{last.lower()}{index}@company.com"


def random_phone():

    return "9" + "".join(random.choices("0123456789",k=9))


def random_status():

    return random.choice(["Active","Inactive"])



# =============================================================================
# Insert Functions
# =============================================================================

def insert_departments(cursor) -> None:
    """
    Inserts department records into the departments table.
    """

    cursor.executemany(
        """
        INSERT INTO departments (
            department_name,
            location,
            annual_budget,
            head_of_department
        )
        VALUES (?, ?, ?, ?)
        """,
        DEPARTMENTS
    )

    print(f"Inserted {len(DEPARTMENTS)} departments.")


def insert_skills(cursor) -> None:
    """
    Inserts skills into the skills table.
    """

    cursor.executemany(
        """
        INSERT INTO skills (
            skill_name,
            category
        )
        VALUES (?, ?)
        """,
        SKILLS
    )

    print(f"Inserted {len(SKILLS)} skills.")


def insert_clients(cursor) -> None:
    """
    Generates and inserts client records.
    """

    clients = []

    for index in range(1, NUMBER_OF_CLIENTS + 1):

        client_name = f"Client {index}"

        country = random.choice([
            "India",
            "USA",
            "Germany",
            "Australia",
            "Canada",
            "Japan",
            "Singapore"
        ])

        industry = random.choice(CLIENT_INDUSTRIES)

        revenue = random.randint(10_000_000, 500_000_000)

        clients.append(
            (
                client_name,
                country,
                industry,
                revenue
            )
        )

    cursor.executemany(
        """
        INSERT INTO clients (
            client_name,
            country,
            industry,
            annual_revenue
        )
        VALUES (?, ?, ?, ?)
        """,
        clients
    )

    print(f"Inserted {NUMBER_OF_CLIENTS} clients.")


def insert_employees(cursor) -> None:
    """
    Generates and inserts employee records.
    """

    employees = []

    for employee_number in range(1, NUMBER_OF_EMPLOYEES + 1):

        first_name = random.choice(FIRST_NAMES)

        last_name = random.choice(LAST_NAMES)

        employees.append(

            (

                first_name,

                last_name,

                random_email(
                    first_name,
                    last_name,
                    employee_number
                ),

                random_phone(),

                random_salary(),

                random_date(),

                random.choice(DESIGNATIONS),

                random.randint(1, 20),

                random.randint(1, len(DEPARTMENTS)),

                random.randint(1, employee_number - 1)
                if employee_number > 5
                else None,

                random_status(),

                random.choice(CITIES),

                COUNTRY

            )

        )

    cursor.executemany(
        """
        INSERT INTO employees (

            first_name,
            last_name,
            email,
            phone,
            salary,
            joining_date,
            designation,
            experience_years,
            department_id,
            manager_id,
            status,
            city,
            country

        )
        VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        )
        """,
        employees
    )

    print(f"Inserted {NUMBER_OF_EMPLOYEES} employees.")



def insert_projects(cursor) -> None:
    """
    Generates and inserts project records.
    """

    projects = []

    project_prefixes = [
        "Apollo",
        "Phoenix",
        "Titan",
        "Orion",
        "Atlas",
        "Mercury",
        "Nova",
        "Neptune",
        "Helios",
        "Pegasus"
    ]

    project_types = [
        "Migration",
        "Platform",
        "Analytics",
        "AI",
        "Automation",
        "Modernization",
        "Transformation",
        "Dashboard",
        "Optimization",
        "Security"
    ]

    for project_number in range(1, NUMBER_OF_PROJECTS + 1):

        project_name = (
            f"{random.choice(project_prefixes)} "
            f"{random.choice(project_types)} {project_number}"
        )

        start_date = random_date(2021)

        projects.append(
            (
                project_name,
                random.randint(1, len(DEPARTMENTS)),
                random.randint(1, NUMBER_OF_CLIENTS),
                random.randint(5_000_000, 100_000_000),
                start_date,
                None,
                random.choice(
                    [
                        "Planning",
                        "Active",
                        "Completed",
                        "On Hold"
                    ]
                ),
                random.choice(TECHNOLOGIES)
            )
        )

    cursor.executemany(
        """
        INSERT INTO projects
        (
            project_name,
            department_id,
            client_id,
            budget,
            start_date,
            end_date,
            status,
            technology
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        projects
    )

    print(f"Inserted {NUMBER_OF_PROJECTS} projects.")


def insert_employee_skills(cursor) -> None:
    """
    Assigns random skills to every employee.
    """

    employee_skills = []

    for employee_id in range(1, NUMBER_OF_EMPLOYEES + 1):

        skills = random.sample(
            range(1, len(SKILLS) + 1),
            random.randint(3, 6)
        )

        for skill in skills:

            employee_skills.append(
                (
                    employee_id,
                    skill
                )
            )

    cursor.executemany(
        """
        INSERT INTO employee_skills
        (
            employee_id,
            skill_id
        )
        VALUES (?, ?)
        """,
        employee_skills
    )

    print(f"Inserted {len(employee_skills)} employee skills.")


def insert_certifications(cursor) -> None:
    """
    Generates certification records.
    """

    certification_names = [
        "Azure Administrator",
        "Azure Developer",
        "Azure Architect",
        "AWS Solutions Architect",
        "Terraform Associate",
        "CKA",
        "CKAD",
        "Power BI",
        "Snowflake",
        "Databricks"
    ]

    issuers = [
        "Microsoft",
        "AWS",
        "HashiCorp",
        "CNCF",
        "Databricks"
    ]

    certifications = []

    for _ in range(NUMBER_OF_CERTIFICATIONS):

        issue_date = random_date(2020)

        certifications.append(
            (
                random.randint(1, NUMBER_OF_EMPLOYEES),
                random.choice(certification_names),
                random.choice(issuers),
                issue_date,
                None
            )
        )

    cursor.executemany(
        """
        INSERT INTO certifications
        (
            employee_id,
            certification_name,
            issuer,
            issue_date,
            expiry_date
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        certifications
    )

    print(f"Inserted {NUMBER_OF_CERTIFICATIONS} certifications.")


def insert_project_assignments(cursor) -> None:
    """
    Assigns employees to projects.
    """

    assignments = []

    project_roles = [
        "Developer",
        "Lead",
        "Tester",
        "Architect",
        "DevOps Engineer",
        "Scrum Master",
        "Project Manager"
    ]

    for _ in range(NUMBER_OF_PROJECT_ASSIGNMENTS):

        assignments.append(
            (
                random.randint(1, NUMBER_OF_EMPLOYEES),
                random.randint(1, NUMBER_OF_PROJECTS),
                random.choice(project_roles),
                random.choice([25, 50, 75, 100])
            )
        )

    cursor.executemany(
        """
        INSERT INTO project_assignments
        (
            employee_id,
            project_id,
            role,
            allocation_percentage
        )
        VALUES (?, ?, ?, ?)
        """,
        assignments
    )

    print(f"Inserted {NUMBER_OF_PROJECT_ASSIGNMENTS} project assignments.")



def seed_database() -> None:
    """
    Seeds the complete database.
    """

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    insert_departments(cursor)
    insert_skills(cursor)
    insert_clients(cursor)
    insert_employees(cursor)
    insert_projects(cursor)
    insert_employee_skills(cursor)
    insert_certifications(cursor)
    insert_project_assignments(cursor)

    connection.commit()

    connection.close()

    print("\nDatabase seeded successfully.")


if __name__ == "__main__":

    seed_database()