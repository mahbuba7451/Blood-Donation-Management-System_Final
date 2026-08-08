# Blood Donation Management System 🩸

A desktop-based Database Management System (DBMS) application developed using Python GUI and SQLite. The system is designed to manage blood donors, blood requests, and donation records efficiently through a simple and user-friendly graphical interface.

---

# Project Information

Project Title: Blood Donation Management System
Developed By: Mahbuba Chowdhury Eity
Student ID: 252-134-003
Course: Database Management System (DBMS)
Project Type: Python GUI & Database Application

---

# About the Project

The Blood Donation Management System is designed to provide an organized way of maintaining information related to blood donation activities.

The application allows users to manage donor information, create and maintain blood requests, and record donations. The project demonstrates the practical implementation of relational database concepts through a Python-based graphical user interface.

# The database is designed around three main entities:

- Donor
- Blood Request
- Donation

The Donation entity acts as the Link Entity between Donor and Blood Request.

This relationship allows the system to identify which donor contributed blood against a particular blood request while maintaining proper database relationships through foreign keys.

---

# Key Features

User Authentication

- User Registration
- User Login
- Input Validation
- Simple and user-friendly authentication interface

# Donor Management

- Add new donor records
- View donor information
- Update existing donor details
- Delete donor records
- Search donor information

# Blood Request Management

- Create new blood requests
- View existing blood requests
- Update request details
- Delete blood requests
- Search request records
- Maintain request status

# Donation Management

- Record a new donation
- Connect donors with blood requests
- View donation records
- Update donation information
- Delete donation records
- Search donation history

# Dashboard

- Centralized navigation
- Donor overview
- Blood request overview
- Donation overview
- Quick access to major system functions

---

# CRUD Operations

The application provides complete CRUD operations for all three main entities.

Entity| Create| Read| Update| Delete
Donor| ✓| ✓| ✓| ✓
Blood Request| ✓| ✓| ✓| ✓
Donation| ✓| ✓| ✓| ✓

# CRUD represents:

- Create — Insert new records
- Read — Retrieve and display existing records
- Update — Modify existing records
- Delete — Remove records from the database

---

# Database Relationship

The basic relationship of the system is:

DONOR
  │
  │
  └──────────┐
             │
             ▼
         DONATION
             ▲
             │
  ┌──────────┘
  │
BLOOD REQUEST

The Donation entity contains references to both:

donor_id
request_id

These attributes are used as Foreign Keys to establish relationships with the Donor and Blood Request entities.

# Conceptually:

Donor (1) ─────< Donation >───── (1) Blood Request

Therefore, a donor can have multiple donation records, and blood requests can be associated with donation records.

---

# DBMS Concepts Implemented

This project demonstrates several fundamental database concepts:

- Relational Database Management System
- Entities and Attributes
- Primary Keys
- Foreign Keys
- Entity Relationships
- Link Entity
- Referential Integrity
- Database Constraints
- Relational Schema
- CRUD Operations
- SQL Queries
- Data Validation

---

# Technologies Used

Technology| Purpose
Python| Application development
Tkinter / CustomTkinter| Graphical User Interface
SQLite| Database Management
SQL| Database queries and CRUD operations
Pillow| Image and graphical resource handling
Visual Studio Code| Development environment

---

# Project Structure

Blood_Donation_System/
│
├── assets/
│   └── Application images and UI resources
│
├── database/
│   ├── blood.db
│   └── schema.sql
│
├── modules/
│   ├── donor.py
│   ├── request.py
│   └── donation.py
│
├── main.py
├── dashboard.py
├── login.py
├── register.py
├── database.py
├── requirements.txt
└── README.md

---

# How to Run the Project

Step 1 — Install Python

Make sure Python 3 is installed on your computer.

Check the installation using:

python --version

Step 2 — Open the Project

Extract the project folder and open it using Visual Studio Code.

Step 3 — Install Dependencies

Open the VS Code terminal inside the project folder and run:

pip install -r requirements.txt

Step 4 — Run the Application

Run:

python main.py

The application should launch automatically.

---

# Database

The project uses an SQLite relational database.

The database file is located inside:

database/blood.db

The database schema can be found in:

database/schema.sql

The application communicates with the database to perform Create, Read, Update, and Delete operations.

---

# Project Objectives

The primary objectives of this project are:

1. To apply theoretical DBMS concepts in a practical application.
2. To design a structured relational database.
3. To establish relationships between multiple entities.
4. To implement CRUD operations for all required entities.
5. To use Primary Keys and Foreign Keys appropriately.
6. To maintain referential integrity between related tables.
7. To integrate a relational database with a Python GUI.
8. To develop a clean and easy-to-use desktop application.

---

# Academic Documentation

A separate project report is provided containing:

- Project Description
- Entity Relationship Diagram (ERD)
- Database Schema
- Entity and Attribute Details
- Table Relationships
- CRUD Implementation Overview

---

# Developer Information

Mahbuba Chowdhury Eity

Student ID: 252-134-003

From: Mtropolitan University ,Sylhet

Database Management System (DBMS) Project

---

# Conclusion

The Blood Donation Management System demonstrates how Python GUI development can be integrated with a relational database to build a practical desktop application.

Through the management of Donors, Blood Requests, and Donations, the project implements essential DBMS concepts including entity relationships, primary and foreign keys, referential integrity, relational schema design, and complete CRUD operations.

The system provides a simple and structured approach to managing blood donation information while fulfilling the core requirements of a DBMS academic project.