# Secure Login System – CodeAlpha Task 3

## Project Overview
This project is a Python-based Secure Login System developed as part of the CodeAlpha Cyber Security Internship.

It allows users to register and log in securely using a username and password.

## Features
- User Registration
- Secure User Login
- PBKDF2 Password Hashing
- Unique Salt Generation
- Strong Password Validation
- SQL Injection Protection
- Secure Password Comparison
- SQLite Database

## Technologies Used
- Python 3
- SQLite
- Visual Studio Code

## Security Improvements
- Replaced direct SHA-256 password hashing with PBKDF2.
- Added unique random salt for every password.
- Implemented strong password validation.
- Used parameterized SQL queries.
- Added secure password hash comparison.

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
py main.py
```

## Project Files
- `main.py` – Main Python application.
- `users.db` – SQLite database (created automatically).
- `Security_Audit_Report.txt` – Security review and findings.
- `README.md` – Project documentation.

## Internship
CodeAlpha Cyber Security Internship – Task 3: Secure Coding Review

**Developed by:** Apurva Anil Kagwade