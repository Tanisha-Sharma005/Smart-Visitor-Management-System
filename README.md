# Smart Visitor Management System

## Overview

Smart Visitor Management System is a backend application developed using FastAPI for managing visitor records securely and efficiently. The system provides authentication, visitor check-in/check-out functionality, user management, and validation mechanisms for identity documents.

## Features

* User Registration and Login
* JWT-based Authentication
* Visitor Check-In and Check-Out
* Visitor Record Management
* Role-based User Support
* Aadhaar Validation
* PAN Validation
* Driving Licence Validation
* Email Validation
* Phone Number Validation
* RESTful API Architecture
* SQLite Database Integration

## Tech Stack

* Python
* FastAPI
* SQLAlchemy
* SQLite
* Pydantic
* JWT Authentication

## Project Structure

```text
Smart-Visitor-Management-System/
│
├── main.py
├── models.py
├── schemas.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore
```

## API Modules

### Authentication

* User Signup
* User Login

### Visitor Management

* Visitor Check-In
* Visitor Check-Out
* Get Visitor Details
* Update Visitor Information

## Database Design

### User Table

* id
* name
* email
* password

### Visitor Table

* visitor_id
* visitor_name
* phone_number
* address
* authority
* id_proof_type
* id_proof_number
* check_in_date
* check_in_time
* check_out_time

## Validation Implemented

* Email Format Validation
* Phone Number Validation
* Aadhaar Number Validation
* PAN Number Validation
* Driving Licence Validation

## Installation

Clone the repository:

```bash
git clone https://github.com/Tanisha-Sharma005/Smart-Visitor-Management-System.git
```

Move to project directory:

```bash
cd Smart-Visitor-Management-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn main:app --reload
```

## API Documentation

After running the application:

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

## Learning Outcomes

* Backend Development using FastAPI
* REST API Design
* JWT Authentication
* Database Modeling using SQLAlchemy
* Input Validation using Pydantic
* CRUD Operations
* API Documentation

## Author

Tanisha Sharma

GitHub: https://github.com/Tanisha-Sharma005

