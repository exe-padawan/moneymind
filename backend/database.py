import sqlite3
import os


def create_database():
    conn = sqlite3.connect("moneymind.db")
    c = conn.cursor()

    print("Current working directory:", os.getcwd())
    print("Database:", os.path.abspath("moneymind.db"))

    c.execute("PRAGMA database_list")
    print(c.fetchall())

    c.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            tran_info TEXT,
            action TEXT,
            amount REAL,
            balance REAL
        )
    """)

    conn.commit()
    return conn, c
def insert_transactions(conn, c, transactions):
    c.execute("DELETE FROM transactions")
    conn.commit()
    for i, transaction in enumerate(transactions):
        try:

            # Determine action & amount
            if transaction["Debit"]:
                action = "debit"
                amount = float(transaction["Debit"].replace(",", ""))
            else:
                action = "credit"
                amount = float(transaction["Credit"].replace(",", "")) if transaction["Credit"] else 0

            c.execute("""
                INSERT INTO transactions
                (date, tran_info, action, amount, balance)
                VALUES (?, ?, ?, ?, ?)
            """, (
                transaction["Tran Date"],
                transaction["Particulars"],
                action,
                amount,
                float(transaction["Balance"].replace(",", ""))
            ))
        except Exception as e:
            print(f"Error at row {i}")
            print(transaction)
            print(e)
            break

    conn.commit()
    

    c.execute("SELECT COUNT(*) FROM transactions")
    print(f"Inserted row {i + 1}")

    conn.close()