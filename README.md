# NVD---CVE-API-Processing
CSV Processing API – Overview

This FastAPI application allows users to upload a CSV file, validates the file, processes the data using Pandas, and stores the records into a SQLite database using SQLAlchemy ORM.

1. Tech Stack Used

FastAPI → Backend framework

Pandas → CSV processing

SQLAlchemy → ORM for database operations

SQLite → Database

CORS Middleware → Allows frontend access

2. Application Flow

Client → Upload CSV → FastAPI → Validate File → Read with Pandas → Validate Columns → Insert into SQLite DB → Return Response

3. Database Configuration

Database: SQLite

File: database.db

ORM: SQLAlchemy

Table Name: users

Table Structure:

id (Integer, Primary Key)

name (String)

age (Integer)

email (String)

The table is automatically created using:

Base.metadata.create_all(bind=engine)

4. CSV Upload Endpoint

Endpoint:
POST /upload-csv

Purpose:
Accepts a CSV file, validates it, processes it, and inserts data into the database.

5. Validations Implemented

File Type Validation
Only .csv files are allowed.

File Size Validation
Maximum size: 5MB.

Required Column Validation
The CSV must contain these columns:

name

age

email

6. CSV Processing

The uploaded file is read as bytes.

It is decoded to UTF-8.

Pandas reads it into a DataFrame.

Each row is iterated.

Data is inserted into the database using SQLAlchemy.

Changes are committed to the database.

7. API Response Example

The API returns:

{
"filename": "users.csv",
"rows_processed": 10,
"rows_inserted": 10,
"columns": ["name", "age", "email"]
}

8. Security Measures Implemented

File extension check

File size limit

Column validation

ORM usage (prevents SQL injection)

9. Possible Improvements

Use bulk_insert for better performance

Add duplicate email validation

Add GET endpoint to fetch users

Add filtering and sorting support

Add proper exception handling with rollback

10. Interview Explanation (Short Version)

“I built a FastAPI backend that processes CSV uploads, validates the file type and structure, parses the data using Pandas, and stores it into a SQLite database using SQLAlchemy ORM. The API includes validation checks and returns processing metadata such as rows inserted and columns detected.”

