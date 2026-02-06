from flask import Flask, render_template, request, redirect, session
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")


def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        db = get_db_connection()
        cursor = db.cursor(dictionary=True)

        cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cursor.fetchone()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["name"] = user["name"]
            cursor.close()
            db.close()
            return redirect("/dashboard")

        cursor.close()
        db.close()
        return "Invalid email or password"

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = generate_password_hash(request.form.get("password"))

        db = get_db_connection()
        cursor = db.cursor(dictionary=True)

        cursor.execute("SELECT id FROM users WHERE email=%s", (email,))
        if cursor.fetchone():
            cursor.close()
            db.close()
            return "Email already exists"

        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
            (name, email, password)
        )
        db.commit()

        cursor.close()
        db.close()
        return redirect("/")

    return render_template("register.html")


@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect("/")

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM expenses WHERE user_id=%s",
        (session["user_id"],)
    )
    expenses = cursor.fetchall()

    cursor.execute(
        "SELECT IFNULL(SUM(amount),0) AS total FROM expenses WHERE user_id=%s",
        (session["user_id"],)
    )
    total = cursor.fetchone()["total"]

    cursor.close()
    db.close()

    return render_template("dashboard.html", expenses=expenses, total=total)


@app.route("/add", methods=["GET", "POST"])
def add_expense():
    if "user_id" not in session:
        return redirect("/")

    if request.method == "POST":
        title = request.form.get("title")
        amount = request.form.get("amount")
        category = request.form.get("category")
        date = request.form.get("date")

        db = get_db_connection()
        cursor = db.cursor()

        cursor.execute(
            "INSERT INTO expenses (user_id, title, amount, category, expense_date) VALUES (%s,%s,%s,%s,%s)",
            (session["user_id"], title, amount, category, date)
        )
        db.commit()

        cursor.close()
        db.close()
        return redirect("/dashboard")

    return render_template("add_expense.html")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_expense(id):
    if "user_id" not in session:
        return redirect("/")

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        title = request.form.get("title")
        amount = request.form.get("amount")
        category = request.form.get("category")
        date = request.form.get("date")

        cursor.execute(
            "UPDATE expenses SET title=%s, amount=%s, category=%s, expense_date=%s WHERE id=%s AND user_id=%s",
            (title, amount, category, date, id, session["user_id"])
        )
        db.commit()
        cursor.close()
        db.close()
        return redirect("/dashboard")

    cursor.execute(
        "SELECT * FROM expenses WHERE id=%s AND user_id=%s",
        (id, session["user_id"])
    )
    expense = cursor.fetchone()

    cursor.close()
    db.close()
    return render_template("edit_expense.html", expense=expense)


@app.route("/delete/<int:id>")
def delete_expense(id):
    if "user_id" not in session:
        return redirect("/")

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id=%s AND user_id=%s",
        (id, session["user_id"])
    )
    db.commit()

    cursor.close()
    db.close()
    return redirect("/dashboard")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
