# User Management Web Application with Authentication

A Flask and SQLite web application where users can register, log in and log out. Passwords are stored securely as hashes, and only logged-in users can view, add, edit or delete user records.

## Technologies Used
- Python: backend logic
- Flask: routes, forms, sessions and flash messages
- SQLite: database (accessed with Python's sqlite3 module)
- Werkzeug: password hashing (generate_password_hash, check_password_hash)
- HTML and CSS: pages, forms and styling

## Database Tables
- accounts (id, username, password): login accounts. Usernames are unique, and passwords are stored as hashes.
- Users (id, name, email): records managed from the user management page.

## Authentication Flow
1. Register: the user enters a username and password on /register. The password is hashed with generate_password_hash and saved in the accounts table. If the username already exists, an error is shown.
2. Login: on /login, the app finds the account by username and checks the typed password against the stored hash with check_password_hash.
3. Session: if the details are correct, the user's id and username are saved in a Flask session, and the user is redirected to /dashboard. If not, the error "Invalid username or password." is shown.
4. Protected routes: the dashboard, user management page, edit and delete routes check the session. Users who are not logged in are redirected to /login.
5. Logout: /logout clears the session and returns the user to the login page with a confirmation message.

## Security Measures
- Passwords are never stored in plain text, only as hashes.
- All SQL queries use ? placeholders to prevent SQL injection.
- Login errors do not reveal whether the username or the password was wrong.
- Protected pages cannot be opened without logging in.

## How to Run
1. Create and activate a virtual environment, then run: pip install flask
2. Run python create_accounts.py once to create the accounts table.
3. Run python app.py and open http://127.0.0.1:5000/login

## Screenshots
Screenshots of registration, login and the dashboard are in the screenshots folder.
