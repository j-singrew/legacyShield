import pdfplumber

with pdfplumber.open("/Users/joshuasingrew/Desktop/GitHub/legacyShield/src/path/lrmvs6,3.pdf") as pdf:
    for page in pdf.pages:
        print(page.extract_text())