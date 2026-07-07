from backend.parser import extract_from_statement
from backend.parser import transactions_logger


def main():
    pdf_path = "statements/jayant_test_statement.pdf"

    table = extract_from_statement(pdf_path)
    transactions = transactions_logger(table)

   


if __name__ == "__main__":
    main()