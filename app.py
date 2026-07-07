import pdfplumber
def extract_from_statement(file_path: str):
    with pdfplumber.open(file_path) as pdf:
        page = pdf.pages[0]
        print(page.extract_table())

extract_from_statement("/Users/jayantjhangiani/projects/moneymind/statements/jayant_test_statement.pdf")

