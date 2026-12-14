
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

DATABASE = "finance.db"


def connect_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_database():
    connection = connect_db()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            type TEXT NOT NULL,
            category TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


@app.route("/")
def home():
    return jsonify({
        "message": "Personal Finance API is running!"
    })


@app.route("/transactions", methods=["GET"])
def get_transactions():
    connection = connect_db()

    rows = connection.execute(
        "SELECT * FROM transactions ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return jsonify([dict(row) for row in rows])


@app.route("/transactions", methods=["POST"])
def add_transaction():
    data = request.get_json(silent=True) or {}

    description = str(data.get("description", "")).strip()
    transaction_type = data.get("type")
    category = str(data.get("category", "Other")).strip()

    try:
        amount = float(data.get("amount"))
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid amount"}), 400

    if not description or len(description) > 100:
        return jsonify({"error": "Invalid description"}), 400

    if amount <= 0:
        return jsonify({"error": "Amount must be positive"}), 400

    if transaction_type not in ["Income", "Expense"]:
        return jsonify({"error": "Invalid transaction type"}), 400

    if not category or len(category) > 50:
        return jsonify({"error": "Invalid category"}), 400

    connection = connect_db()

    cursor = connection.execute("""
        INSERT INTO transactions
        (description, amount, type, category)
        VALUES (?, ?, ?, ?)
    """, (description, amount, transaction_type, category))

    connection.commit()
    transaction_id = cursor.lastrowid
    connection.close()

    return jsonify({
        "message": "Transaction added",
        "id": transaction_id
    }), 201


@app.route("/summary", methods=["GET"])
def summary():
    connection = connect_db()

    income = connection.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions WHERE type = 'Income'
    """).fetchone()[0]

    expenses = connection.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions WHERE type = 'Expense'
    """).fetchone()[0]

    connection.close()

    return jsonify({
        "income": income,
        "expenses": expenses,
        "balance": income - expenses
    })


create_database()

if __name__ == "__main__":
    app.run(debug=False)
