from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("events.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS registrations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT NOT NULL,
                event TEXT NOT NULL
            )
        """)

@app.route("/")
def home():
    events = [
        "Web Development Workshop",
        "Python Programming",
        "AI and Machine Learning",
        "Data Science Seminar"
    ]
    return render_template("index.html", events=events)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        phone = request.form["phone"].strip()
        event = request.form["event"]

        if not all([name, email, phone, event]):
            return "Please fill in all fields.", 400

        with get_db() as db:
            db.execute("""
                INSERT INTO registrations
                (name, email, phone, event)
                VALUES (?, ?, ?, ?)
            """, (name, email, phone, event))

        return redirect(url_for("success"))

    events = [
        "Web Development Workshop",
        "Python Programming",
        "AI and Machine Learning",
        "Data Science Seminar"
    ]
    return render_template("register.html", events=events)

@app.route("/success")
def success():
    return render_template("success.html")

@app.route("/registrations")
def registrations():
    with get_db() as db:
        data = db.execute(
            "SELECT * FROM registrations ORDER BY id DESC"
        ).fetchall()

    return render_template("registrations.html", registrations=data)

if __name__ == "__main__":
    create_table()
    app.run(debug=True)