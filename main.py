from backend.parser import extract_from_statement
from backend.parser import transactions_logger
from backend.database import create_database
from backend.database import insert_transactions


def run_parser():
    pdf_path = "statements/jayant_test_statement.pdf"

    table = extract_from_statement(pdf_path)
    transactions = transactions_logger(table)

    return transactions


def run_database(transactions):
    db_result = create_database()
    if db_result is None:
        raise RuntimeError("create_database() returned None; database initialization failed.")

    if isinstance(db_result, tuple) and len(db_result) == 2:
        conn, c = db_result
    else:
        conn = db_result
        c = conn.cursor()

    insert_transactions(conn, c, transactions)


def main():
    # Parse PDF
    transactions = run_parser()

    print(f"Parser runtime executed successfully.")
    print(f"Transactions extracted: {len(transactions)}")

    if transactions:
        print("Sample transaction:")
        print(transactions[1])

    # Store in database
    run_database(transactions)

    print("Database runtime executed successfully.")


if __name__ == "__main__":
    main()