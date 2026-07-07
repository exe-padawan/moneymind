def extract_from_statement(statement_path):
    raise NotImplementedError("extract_from_statement is not implemented")

def transactions_logger(table):
    raise NotImplementedError("transactions_logger is not implemented")

def main():
    table = extract_from_statement("/Users/jayantjhangiani/projects/moneymind/statements/jayant_test_statement.pdf")
    transactions = transactions_logger(table)

if __name__ == "__main__":
    main()