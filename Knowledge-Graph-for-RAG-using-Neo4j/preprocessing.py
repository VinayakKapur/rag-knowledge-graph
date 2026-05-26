from pdfminer.converter import HTMLConverter
from pdfminer.layout import LAParams
from pdfminer.pdfdocument import PDFDocument
from pdfminer.pdfpage import PDFPage
from pdfminer.pdfparser import PDFParser
from pdfminer.pdfinterp import PDFResourceManager, PDFPageInterpreter
from bs4 import BeautifulSoup
from io import StringIO

# Step 1: Convert PDF to HTML using pdfminer
def pdf_to_html(pdf_file_path, html_file_path):
    output_string = StringIO()

    with open(pdf_file_path, 'rb') as in_file:
        parser = PDFParser(in_file)
        doc = PDFDocument(parser)
        rsrcmgr = PDFResourceManager()
        device = HTMLConverter(rsrcmgr, output_string, laparams=LAParams())
        interpreter = PDFPageInterpreter(rsrcmgr, device)
        for page in PDFPage.create_pages(doc):
            interpreter.process_page(page)

    with open(html_file_path, 'w') as out_file:
        out_file.write(output_string.getvalue())

# Step 2: Preprocess HTML file using original code
def read_local_html(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

# def extract_text_from_html(html):
#     soup = BeautifulSoup(html, 'html.parser')

#     # Extract headings and paragraphs
#     headings = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
#     paragraphs = soup.find_all('p')

#     # Pair headings with paragraphs
#     content = []
#     current_heading = None
#     for element in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p']):
#         if element.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
#             if current_heading:
#                 content.append(current_heading)
#             # Add "Section:" before the heading text
#             current_heading = f"Section: {element.get_text().strip()}\n"
#         elif element.name == 'p':
#             if current_heading:
#                 current_heading += f"{element.get_text().strip()}\n"
#             else:
#                 content.append(f"{element.get_text().strip()}\n")
#     if current_heading:
#         content.append(current_heading)

#     return ''.join(content)

def extract_text_from_html(html):
    soup = BeautifulSoup(html, 'html.parser')
    content = []
    for element in soup.find_all(True):
        content.append(element.get_text())
    return '\n'.join(content)

def save_text_to_file(text, output_path):
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(text)

# Main code
pdf_file_path = r'data/raw/test1.pdf'
html_file_path = r'data/raw/test1.html'
txt_file_path = r'data/cleaned/test1.txt'

# Step 1: Convert PDF to HTML
pdf_to_html(pdf_file_path, html_file_path)

# Step 2: Preprocess HTML file
html_content = read_local_html(html_file_path)
extracted_text = extract_text_from_html(html_content)
save_text_to_file(extracted_text, txt_file_path)
print(f"Text has been extracted and saved")