import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def create_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )


def add_expense(amount, category, description):
    conn = create_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO expenses (amount, category, description)
    VALUES (%s, %s, %s)
    """

    cursor.execute(
        query,
        (amount, category, description)
    )

    conn.commit()

    cursor.close()
    conn.close()


def get_expenses():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, amount, category, description, expense_date
        FROM expenses
        ORDER BY expense_date DESC
    """)

    records = cursor.fetchall()

    cursor.close()
    conn.close()

    return records

def update_expense(expense_id, amount, category, description):
    conn = create_connection()
    cursor = conn.cursor()

    query = """
    UPDATE expenses
    SET amount = %s, category = %s, description = %s
    WHERE id = %s
    """
    cursor.execute(query, (amount, category, description, expense_id))

    conn.commit()
    cursor.close()
    conn.close()


def delete_expense(expense_id):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = %s",
        (expense_id,)
    )

    conn.commit()
    cursor.close()
    conn.close()

def set_budget(category, monthly_limit):
    conn = create_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO budgets (category, monthly_limit)
    VALUES (%s, %s)
    ON DUPLICATE KEY UPDATE monthly_limit = %s
    """

    cursor.execute(
        query,
        (category, monthly_limit, monthly_limit)
    )

    conn.commit()
    cursor.close()
    conn.close()


def get_budgets():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, monthly_limit
        FROM budgets
        ORDER BY category
    """)

    records = cursor.fetchall()

    cursor.close()
    conn.close()

    return records