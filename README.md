# CarsWeb

## Project Title and Overview

CarsWeb is a website for a car export business. It is used to keep track of vehicles, clients and yards. I made it for my Secure Web Development CA.

The main security focus of the project is safe login and sessions, checking each user's role on the server, stopping common attacks (SQL injection, XSS and CSRF) and keep an audit log that cannot be changed.

Built with Python FastAPI, Jinja templates, SQLite and SQLAlchemy.

## Features and Security Objectives

Features:

- Log in and log out
- Add, edit, view and delete vehicles
- Add, edit, view and delete clients
- Add, edit, view and delete yards
- Admin can add users and disable or enable them
- Admin can view the audit log

There are 3 roles:

- Admin - can do everything, including deleting records, adding users and viewing the audit log
- Staff - can view, add and edit vehicles, clients and yards
- Guest - can only view vehicles

Security objectives:

- Only logged in users can use the website
- Users can only do what their role allows
- Passwords are stored safely
- Stop SQL injection, XSS and CSRF attacks
- Check all input on the server
- Record important actions in an audit log

## Project Structure

```
CarsWeb/
  app/
    main.py            starts the app, error pages and security headers
    config.py          settings (database, cookie, timeouts, lockout)
    database.py        database connection
    models.py          database tables and audit log triggers
    auth.py            checks if user is logged in and their role
    security.py        password hashing, sessions and CSRF tokens
    validation.py      checks form input
    audit.py           adds entries to the audit log
    templates_setup.py Jinja templates setup
    routes/            pages for login, vehicles, clients, yards, users and audit log
    templates/         HTML pages
    static/            CSS file and dropdown arrow image
  create_admin.py      creates the first admin account
  requirements.txt     packages needed to run the app
  requirements-dev.txt packages for testing (Bandit)
  .env.example         example settings
  .gitignore           files not added to git (database, .env, .venv)
```

## Setup and Installation Instructions

1. Install Python 3.

2. Clone the repository:

```
git clone https://github.com/eleven-dinos/CarsWeb.git
cd CarsWeb
```

3. Create a virtual environment and install the packages:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

4. Settings (optional). The settings are in `.env.example`:

- `CARSWEB_DATABASE_URL` - where the database file is saved, default is `sqlite:///./carsweb.db`
- `CARSWEB_COOKIE_SECURE` - default is `true`. If the login does not work on http, set it to `false`

Example:

```
export CARSWEB_COOKIE_SECURE=false
```

5. Create the first admin account:

```
python create_admin.py
```

6. Start the website:

```
uvicorn app.main:app
```

7. Open http://127.0.0.1:8000 in the browser.

## Usage Guidelines

1. Log in with the admin account.
2. Go to Users and add Staff or Guest users.
3. Go to Yards and add a yard first, because every vehicle needs a yard.
4. Go to Clients and add clients.
5. Go to Vehicles and add vehicles. Picking a client is optional.
6. Use Edit and Delete on each list to change or remove records. Only Admin can delete.
7. Go to Audit log to see who did what.
8. Click Log out when finished.

Notes:

- A yard or client cannot be deleted if a vehicle is still using it.
- You are logged out after 15 minutes of no activity.
- After 5 wrong passwords the account is locked for 15 minutes.

## Security Improvements

- Passwords are hashed with Argon2id
- Account is locked for 15 minutes after 5 wrong passwords
- Login shows the same error message for wrong username and wrong password
- Sessions are stored on the server and expire after 15 minutes of no activity
- Session cookie is HttpOnly, Secure and SameSite=Strict
- Roles are checked on the server for every page
- All forms have a CSRF token
- All input is checked on the server
- SQLAlchemy is used for database queries, so no SQL is built from user input
- Jinja escapes user data, so scripts typed into forms are shown as text
- Audit log records logins and every add, edit and delete, and it cannot be changed or deleted
- Security headers are added to every response

## Testing Process

Manual testing:

I tested the website by hand with the Admin, Staff and Guest accounts:

- Opened pages a role is not allowed to see by typing the URL
- Entered wrong passwords 5 times to check the lockout
- Sent forms with a wrong CSRF token
- Entered invalid data like empty fields, letters in the price and a price of 0
- Typed `<script>` in a client name to check it is shown as text
- Tried to change the audit log in the database

Bandit (static code analysis):

```
pip install -r requirements-dev.txt
bandit -r app create_admin.py
```

Key findings:

- Bandit found 0 high, 0 medium and 4 low issues. The 4 low ones are about `password = ""` and are false positives.
- Staff could open the audit log by typing /audit. This was fixed so only admins can open it.
- The audit log showed the new vehicle values as the old values after an edit. This was fixed.

## Contributions and References

Frameworks and libraries used:

- FastAPI - https://fastapi.tiangolo.com
- Jinja2 - https://jinja.palletsprojects.com
- SQLAlchemy - https://www.sqlalchemy.org
- SQLite - https://www.sqlite.org
- argon2-cffi - https://argon2-cffi.readthedocs.io
- Bandit - https://bandit.readthedocs.io

References:

- OWASP Top 10 - https://owasp.org/www-project-top-ten
- OWASP Password Storage Cheat Sheet - https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- OWASP Session Management Cheat Sheet - https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
- OWASP CSRF Prevention Cheat Sheet - https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
