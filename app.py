from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from flask import Flask, render_template, request, redirect, flash, session
app = Flask(__name__)
app.secret_key = "any-random-text-here"


@app.route("/", methods=["GET", "POST"])
def home():
    if "username" not in session:
        return redirect("/login")
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()

        conn = sqlite3.connect("database.db")
        users = conn.execute("SELECT * FROM Users").fetchall()

        if not name or not email:
            conn.close()
            return render_template("index.html", people=users, error="Name and email cannot be blank.")

        existing = conn.execute("SELECT * FROM Users WHERE email=?", (email,)).fetchone()
        if existing:
            conn.close()
            return render_template("index.html", people=users, error="This email is already registered.")

        conn.execute("INSERT INTO Users(name,email) VALUES(?,?)", (name, email))
        conn.commit()
        conn.close()
        flash("User added successfully.")
        return redirect("/")

    # GET: show all users, or only matches if a search was typed
    q = request.args.get("q", "").strip()
    conn = sqlite3.connect("database.db")
    if q:
        users = conn.execute("SELECT * FROM Users WHERE name LIKE ?", ("%" + q + "%",)).fetchall()
    else:
        users = conn.execute("SELECT * FROM Users").fetchall()
    conn.close()
    return render_template("index.html", people=users, q=q)

@app.route("/delete/<int:user_id>")
def delete(user_id):
    if "username" not in session:
        return redirect("/login")
    conn = sqlite3.connect("database.db")
    conn.execute("DELETE FROM Users WHERE id=?", (user_id,))
    conn.commit()
    conn.close()
    flash("User deleted.")
    return redirect("/")


@app.route("/edit/<int:user_id>", methods=["GET", "POST"])
def edit(user_id):
    if "username" not in session:
        return redirect("/login")
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        conn = sqlite3.connect("database.db")
        conn.execute("UPDATE Users SET name=?, email=? WHERE id=?", (name, email, user_id))
        conn.commit()
        conn.close()
        flash("User updated.")
        return redirect("/")

    conn = sqlite3.connect("database.db")  
    user = conn.execute("SELECT * FROM Users WHERE id=?", (user_id,)).fetchone()
    conn.close()
    return render_template("edit.html", user=user)

@app.route("/register", methods=["GET", "POST"])
def register():
    if "username" in session:
        return redirect("/dashboard")
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]

        confirm = request.form["confirm"]

        if len(password) < 6:
            return render_template("register.html", error="Password must be at least 6 characters.")
        if password != confirm:
            return render_template("register.html", error="Passwords do not match.")

        hashed = generate_password_hash(password)   # scramble the password

        conn = sqlite3.connect("database.db")
        try:
            conn.execute("INSERT INTO accounts(username, password) VALUES(?, ?)", (username, hashed))
            conn.commit()
        except sqlite3.IntegrityError:               # username already taken (UNIQUE)
            conn.close()
            return render_template("register.html", error="Username already exists.")
        conn.close()
        flash("Account created. Please log in.")
        return redirect("/login")
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if "username" in session:
        return redirect("/dashboard")
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
    
        account = conn.execute("SELECT * FROM accounts WHERE username=?", (username,)).fetchone()
        conn.close()

        
        if account and check_password_hash(account[2], password):
            session["user_id"] = account[0]
            session["username"] = account[1]
            return redirect("/dashboard")          # test only, replaced in the next step
        else:
            return render_template("login.html", error="Invalid username or password.")

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "username" not in session:          # no wristband, so back to login
        return redirect("/login")
    return render_template("dashboard.html", username=session["username"])  

@app.route("/logout")
def logout():
    session.clear()            # remove the "wristband"
    flash("You have been logged out.")
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)
    