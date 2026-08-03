-- ============================================================================
-- Project : Enterprise Text-to-SQL AI Assistant
-- File    : schema.sql
--
-- Description:
--     Defines the complete database schema for the AI Database Assistant.
--
-- Author  : Rajas Pachipulusu
-- ============================================================================

PRAGMA foreign_keys = ON;

-- ============================================================================
-- Departments
-- ============================================================================

CREATE TABLE IF NOT EXISTS departments (
    department_id INTEGER PRIMARY KEY AUTOINCREMENT,
    department_name TEXT NOT NULL UNIQUE,
    location TEXT NOT NULL,
    annual_budget REAL NOT NULL,
    head_of_department TEXT NOT NULL
);

-- ============================================================================
-- Employees
-- ============================================================================

CREATE TABLE IF NOT EXISTS employees (
    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,

    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,

    email TEXT NOT NULL UNIQUE,
    phone TEXT,

    salary REAL NOT NULL,

    joining_date TEXT NOT NULL,

    designation TEXT NOT NULL,

    experience_years INTEGER NOT NULL,

    department_id INTEGER NOT NULL,

    manager_id INTEGER,

    status TEXT NOT NULL CHECK(status IN ('Active','Inactive')),

    city TEXT NOT NULL,

    country TEXT NOT NULL,

    FOREIGN KEY(department_id)
        REFERENCES departments(department_id),

    FOREIGN KEY(manager_id)
        REFERENCES employees(employee_id)
);

-- ============================================================================
-- Clients
-- ============================================================================

CREATE TABLE IF NOT EXISTS clients (

    client_id INTEGER PRIMARY KEY AUTOINCREMENT,

    client_name TEXT NOT NULL UNIQUE,

    country TEXT NOT NULL,

    industry TEXT NOT NULL,

    annual_revenue REAL NOT NULL
);

-- ============================================================================
-- Projects
-- ============================================================================

CREATE TABLE IF NOT EXISTS projects (

    project_id INTEGER PRIMARY KEY AUTOINCREMENT,

    project_name TEXT NOT NULL,

    department_id INTEGER NOT NULL,

    client_id INTEGER NOT NULL,

    budget REAL NOT NULL,

    start_date TEXT NOT NULL,

    end_date TEXT,

    status TEXT NOT NULL CHECK(status IN ('Planning','Active','Completed','On Hold')),

    technology TEXT NOT NULL,

    FOREIGN KEY(department_id)
        REFERENCES departments(department_id),

    FOREIGN KEY(client_id)
        REFERENCES clients(client_id)
);

-- ============================================================================
-- Skills
-- ============================================================================

CREATE TABLE IF NOT EXISTS skills (

    skill_id INTEGER PRIMARY KEY AUTOINCREMENT,

    skill_name TEXT NOT NULL UNIQUE,

    category TEXT NOT NULL
);

-- ============================================================================
-- Employee Skills
-- ============================================================================

CREATE TABLE IF NOT EXISTS employee_skills (

    employee_id INTEGER NOT NULL,

    skill_id INTEGER NOT NULL,

    PRIMARY KEY(employee_id, skill_id),

    FOREIGN KEY(employee_id)
        REFERENCES employees(employee_id)
        ON DELETE CASCADE,

    FOREIGN KEY(skill_id)
        REFERENCES skills(skill_id)
        ON DELETE CASCADE
);

-- ============================================================================
-- Certifications
-- ============================================================================

CREATE TABLE IF NOT EXISTS certifications (

    certification_id INTEGER PRIMARY KEY AUTOINCREMENT,

    employee_id INTEGER NOT NULL,

    certification_name TEXT NOT NULL,

    issuer TEXT NOT NULL,

    issue_date TEXT NOT NULL,

    expiry_date TEXT,

    FOREIGN KEY(employee_id)
        REFERENCES employees(employee_id)
        ON DELETE CASCADE
);

-- ============================================================================
-- Project Assignments
-- ============================================================================

CREATE TABLE IF NOT EXISTS project_assignments (

    assignment_id INTEGER PRIMARY KEY AUTOINCREMENT,

    employee_id INTEGER NOT NULL,

    project_id INTEGER NOT NULL,

    role TEXT NOT NULL,

    allocation_percentage INTEGER NOT NULL,

    FOREIGN KEY(employee_id)
        REFERENCES employees(employee_id)
        ON DELETE CASCADE,

    FOREIGN KEY(project_id)
        REFERENCES projects(project_id)
        ON DELETE CASCADE
);