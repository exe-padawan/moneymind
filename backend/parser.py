import pdfplumber
def extract_from_statement(file_path: str):
    with pdfplumber.open(file_path) as pdf:
        page = pdf.pages[0]
        table= (page.extract_table())
        return table



def transactions_logger(table):
    if not table or len(table) < 2:
        return []
    transactions = []
    header = table[0]
    for row in table[1:]:
        transaction = dict(zip(header, row))
        transactions.append(transaction)
    return transactions


print("Parser module loaded successfully.")