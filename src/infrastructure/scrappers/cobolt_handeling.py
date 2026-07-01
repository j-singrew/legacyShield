import pdfplumber
import re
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

COBOL_FEATURES = {
    "divisions": [
        "IDENTIFICATION DIVISION",
        "ENVIRONMENT DIVISION",
        "DATA DIVISION",
        "PROCEDURE DIVISION"
    ],
    "sections": [
        "WORKING-STORAGE SECTION",
        "FILE SECTION",
        "LINKAGE SECTION"
    ],
    "sql": [
        "EXEC SQL",
        "END-EXEC"
    ],
    "verbs": [
        "MOVE",
        "COMPUTE",
        "PERFORM",
        "CALL",
        "DISPLAY"
    ],
    "data": [
        "PIC",
        "PICTURE",
        "VALUE",
        "OCCURS",
        "REDEFINES"
    ],
    "storage":[
        "LOCAL-STORAGE SECTION",
        "WORKING-STORAGE SECTION"
    ],
    "configuration":[
        "CONFIGURATION SECTION"
    ]
}

def context_detection(line):
    pass

def confidence_score(line,window_size=None,start_line=None):
    pass

def validation_pipline():
    pass

def line_analysis(page_lines):
    
    for line in page_lines:
        line_score = 0
        line_test = []
        line_attributes = []
        line_text = line["text"]

        normalised_line_text = line_text.upper()
        variable_name_pattern = r'\b[A-Z][A-Z0-9-]{2,}\b'
        cobolt_structure_pattern = r'^(?!.*DIVISION)(?!.*PIC)(?!.*VALUE).*?\s+[0-9]+$'

        if line_text.isupper() and len(line_text) > 2 :

            line_attributes.append("line all upper")
            line_score+=20

        line_start = line_text[:2]


        if line_start.isdigit() :
            line_attributes.append("line start with integer")
            line_score+=30

        for key in COBOL_FEATURES.keys():
            value_list = COBOL_FEATURES[key]
            
            for value in value_list:
                line = normalised_line_text 

                x = re.search(f"^{value}$",line)

                if x != None:

                    print("x",x)
                    print("Matched word ",x.group())

                    word_index = line.index(x.group())                      
                    if re.match(  cobolt_structure_pattern,word_index):

                        print("Index test ",word_index)

                        line_test.append(line)
                        line_attributes.append("line contains word of interest")
                        line_score+=20

        if re.search(variable_name_pattern,normalised_line_text):
                    line_attributes.append("line Contained potential Variable name")
                    line_score+=10
                

        if line_score > 0:
            print(line_text,line_attributes,line_score)
                



                

        
    with open("line_text.txt","a") as f:
            for line in line_test:
                f.write(line)







    


def line_elemnt_extraction(page):
    page_lines  = []
    for page_number in range(0,len(page)-1):
        lines = page[page_number].splitlines(keepends=True)
        for j in  range(0,len(lines)-1):
            line_text = lines[j]
            line_meta_data = {"text":line_text,"page number":page_number+1,"line index":j}
            page_lines.append(line_meta_data)
    return page_lines




def pdfplummer_cobol_handler():
    with pdfplumber.open("/Users/joshuasingrew/Desktop/GitHub/legacyShield/src/path/lrmvs6,3.pdf") as pdf:
        page_texts = []
        for i in range(0,len(pdf.pages)):

            page = pdf.pages[i]
            page_text = page.extract_text()
            page_texts .append(page_text)

        return page_texts


            

def cobolPdfHandler():
    page = pdfplummer_cobol_handler()
    page_lines = line_elemnt_extraction(page)
    line = line_analysis(page_lines)
    print(line)



cobolPdfHandler()



