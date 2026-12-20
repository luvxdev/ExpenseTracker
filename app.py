
import os
from flask import Flask, render_template, request, redirect
import mysql.connector
from dotenv import load_dotenv
from datetime import date

# Load environment variables from .env
load_dotenv()

app = Flask(__name__)

# Database connection
def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


@app.route("/")
def home():
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "SELECT * FROM expenses ORDER BY expense_date DESC"
    )
    expenses = cursor.fetchall()

    cursor.execute("SELECT SUM(amount) FROM expenses")
    result = cursor.fetchone()
    total = result[0] if result and result[0] is not None else 0

    cursor.close()
    db.close()

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        today=date.today().isoformat()
    )


@app.route("/add", methods=["POST"])
def add_expense():
    title = request.form["title"]
    amount = request.form["amount"]
    category = request.form["category"]
    expense_date = request.form["expense_date"]

    db = get_db()
    cursor = db.cursor()

    sql = """
        INSERT INTO expenses
        (title, amount, category, expense_date)
        VALUES (%s, %s, %s, %s)
    """

    cursor.execute(
        sql,
        (title, amount, category, expense_date)
    )

    db.commit()
    cursor.close()
    db.close()

    return redirect("/")


@app.route("/delete/<int:id>", methods=["POST"])
def delete_expense(id: int):
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = %s",
        (id,)
    )

    db.commit()
    cursor.close()
    db.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
