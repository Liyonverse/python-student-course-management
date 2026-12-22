# Student & Course Management System

> **Disclaimer:** This is an early-stage learning project built to
> practice fundamental programming concepts. It was developed when I was
> at the beginning of my software development journey. The project
> focuses on basic Python programming, introductory Object-Oriented
> Programming (OOP), simple application architecture, and SQL queries.
> It is not intended to demonstrate advanced software engineering
> practices or modern application development standards. Please consider
> its learning purpose and development stage when evaluating this
> project.

## About the Project

A simple command-line-based Student and Course Management System
developed using Python and Microsoft SQL Server.

The application allows users to perform basic management operations for
two entities: Students and Courses.

The main purpose of this project was to gain practical experience with
Python, understand basic OOP concepts, practice SQL queries, and explore
a beginner-friendly layered application architecture.

## Technologies Used

-   **Programming Language:** Python
-   **Database:** Microsoft SQL Server
-   **Environment Configuration:** python-dotenv
-   **User Interface:** Command Line Interface (CLI)

## Project Architecture

The project follows a simple layered architecture to separate database
operations, business logic, and application configuration.

``` text
Project/
│
├── config/
│   └── Database configuration
│
├── repository/
│   └── Database operations
│
├── service/
│   └── Business logic
│
├── main.py
│
├── .env
└── requirements.txt
```

### Architecture Layers

**1. Config Layer**

-   Handles database configuration.
-   Uses environment variables to manage database connection settings.

**2. Repository Layer**

-   Handles database operations.
-   Executes SQL queries.
-   Performs basic CRUD operations for Students and Courses.

**3. Service Layer**

-   Contains basic business logic.
-   Acts as an intermediary between the application interface and
    repository layer.

## Core Features

-   Student management
-   Course management
-   Basic CRUD operations (Create, Read, Update, Delete)
-   SQL Server database connectivity
-   Command-line interaction

## Learning Objectives

Through this project, I practiced:

-   Python fundamentals.
-   Introduction to Object-Oriented Programming.
-   Basic application structure and separation of concerns.
-   Repository and service layer concepts.
-   Connecting Python applications with Microsoft SQL Server.
-   Writing and executing SQL queries.
-   Managing environment variables using `python-dotenv`.

## Project Scope & Limitations

This project intentionally keeps things simple.

-   No relationships between Student and Course entities.
-   No database constraints.
-   No authentication or authorization.
-   No advanced validation mechanisms.
-   No web interface or API.
-   No advanced architecture or design patterns.

These limitations reflect the original learning objectives of the
project.

## Author

**Liyon**

An aspiring Software Engineer focused on learning software development,
backend engineering, and building practical projects.
