import sqlite3
from flask import Flask, render_template, request, redirect, flash

app = Flask(__name__)
app.secret_key = "any-random-text-here"


@app.route("/", methods=["GET", "POST"])
def home():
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
    conn = sqlite3.connect("database.db")
    conn.execute("DELETE FROM Users WHERE id=?", (user_id,))
    conn.commit()
    conn.close()
    flash("User deleted.")
    return redirect("/")


@app.route("/edit/<int:user_id>", methods=["GET", "POST"])
def edit(user_id):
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


if __name__ == "__main__":
    app.run(debug=True)
    