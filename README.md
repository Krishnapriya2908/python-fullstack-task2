# User Management Web Application

A web application built with Flask that lets users add their name and email through a form. The details are saved in a SQLite database and shown in a styled table on the same page.

## Technologies Used
- Python: programming language used for the backend logic
- Flask: backend web framework that handles routes and form data
- SQLite: database used to store the users (accessed with Python's sqlite3 module)
- HTML: structure of the page, including the form and the table
- CSS: styling of the form and the table

## Project Flow
1. The user fills in the name and email on the form on the home page.
2. On clicking Add User, the browser sends a POST request to the "/" route in Flask.
3. Flask checks that the request method is POST and reads the submitted values using request.form.
4. The values are inserted into the users table in database.db using the sqlite3 module and committed.
5. Flask redirects back to the home page, so refreshing does not submit the form again.
6. On the home page, Flask fetches all users with a SELECT query and passes them to index.html, where a Jinja for loop displays them in a styled table.

