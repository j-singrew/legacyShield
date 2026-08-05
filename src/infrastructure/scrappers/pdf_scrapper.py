import pdfplumber
"""


"""

def file():
    text = []
    with pdfplumber.open("/Users/joshuasingrew/Desktop/GitHub/legacyShield/src/path/lrmvs6,4.pdf") as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            text.append(page_text)
        return text

text = file()

with open("file.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(text))





