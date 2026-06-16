import pdfplumber
"""
first word fully caps 
somtimes starts with number eg.0.1

The syntactical hierarchy follows this form:
• IDENTIFICATION DIVISION 
– Paragraphs
- Entries
• Clauses
• ENVIRONMENT DIVISION
– Sections
- Paragraphs
• Entries
– Clauses
- Phrases
• DATA DIVISION
– Sections
- Entries
• Clauses
– Phrases
• PROCEDURE DIVISION
– Sections
- Paragraphs
• Sentences
– Statements
- Phrases

Entries
An entry is a series of clauses that ends with a separator period. Entries are constructed in the
identification, environment, and data divisions.
Clauses
A clause is an ordered set of consecutive COBOL character-strings that specifies an attribute of an entry.
Clauses are constructed in the identification, environment, and data divisions.
Sentences
A sentence is a sequence of one or more statements that ends with a separator period. Sentences are
constructed in the PROCEDURE DIVISION.
Statements
A statement specifies an action to be taken by the program. Statements are constructed in the
PROCEDURE DIVISION.
For descriptions of the different types of statements, see:
• “Imperative statements” on page 277
• “Conditional statements” on page 279
• Chapter 7, “Scope of names,” on page 63
• Chapter 22, “Compiler-directing statements,” on page 545
Phrases
Each clause or statement in a program can be subdivided into smaller units called phrases.
54 Enterprise COBOL for z/OS: Enterprise COBOL for z/OS, V6.3 Language Reference
"""
"""
TASK - Keyword context detection
TASK - line confidence detection 
"""
def context_detection(line):
    pass

def confidence_score(line,window_size=None,start_line=None):
    pass

def validation_pipline():
    pass

def line_elemnt_extraction(page):
    page_lines  = []
    for page_number in range(0,len(page)-1):
        lines = page[page_number].splitlines(keepends=True)
        for j in  range(0,len(lines)-1):
            line_text = lines[j]
            line_meta_data = {"text":line_text,"page number":page_number+1,"line index":j}
            page_lines.append(line_meta_data)

    print(page_lines)




def pdfplummer_cobol_handler():
    with pdfplumber.open("/Users/joshuasingrew/Desktop/GitHub/legacyShield/src/path/lrmvs6,3.pdf") as pdf:
        page_texts = []
        for i in range(0,len(pdf.pages)):

            page = pdf.pages[i]
            page_text = page.extract_text()
            page_texts .append(page_text)
        

        line_elemnt_extraction(page_texts)

            



def cobolt_handler():
    split = []
    f = open("file.txt", "r") 
    for line in f:
        split.append(line)
        print(line)
    confidence_score(split)
    return split



d = pdfplummer_cobol_handler()
