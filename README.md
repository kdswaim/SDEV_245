# SDEV_245
Assignments for my SDEV_245 secure coding class at Ivy Tech Community College (2026).

## Simple Authentication and Access Control App

### Overview
This is a basic Python script to demonstrate the use and importance of authentication, user roles, and access control.

The program simulates a login using hardcoded users:
- Kristen (admin)
- Dillion (user)

After logging in, the user can attempt to access different actions. Each action is restricted based on the user's role.

### Features
- Simulated login system
- Two roles: admin and user
- Role-based access control:
  - Admin-only function
  - User-only function

### CIA Triad Explanation (Confidentiality)

This application demonstrates **Confidentiality**, which means restricting access to information based on authorization.

In this program, only users with the **"admin"** role can access the admin function, while user roles can access the user function.

This prevents unauthorized access by making sensitive actions available only to the appropriate role.

### How to Run

```bash
python simple_auth_app.py
