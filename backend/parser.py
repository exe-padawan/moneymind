import pdfplumber

def extract_from_statement(file_path: str):
    all_rows = []

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            table = page.extract_table()

            if table:
                if not all_rows:
                    all_rows.extend(table)      # First page includes header
                else:
                    all_rows.extend(table[1:])  # Skip repeated header

    return all_rows

def transactions_logger(table):
    if not table:
        return []

    transactions = []
    header = table[0]

    for row in table[1:]:
        # Skip malformed rows
        if len(row) != len(header):
            continue

        transaction = dict(zip(header, row))

        particulars = (transaction.get("Particulars") or "").strip()
        date = (transaction.get("Tran Date") or "").strip()
        balance = (transaction.get("Balance") or "").strip()

        # Skip blank rows
        if not any(transaction.values()):
            continue

        # Skip repeated headers
        if particulars == "Particulars":
            continue

        # Skip opening balance
        if "OPENING BALANCE" in particulars.upper():
            continue

        # Skip transaction total rows
        if "TRANSACTION TOTAL" in particulars.upper():
            continue

        # Skip anything without a date
        if not date:
            continue

        # Skip anything without a balance
        if not balance:
            continue

        transactions.append(transaction)

    return transactions