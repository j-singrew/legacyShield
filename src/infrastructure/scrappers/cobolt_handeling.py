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
        "LINKAGE SECTION",
        "DIVISION",
        "SECTION",
        "WORKING-STORAGE",
        "LOCAL-STORAGE",
        "LINKAGE",
        "FILE",
        "REPORT",
        "SCREEN",
    ],
    "sql": [
        "EXEC",
        "SQL",
        "END-EXEC",
        "CICS",
        "DLI",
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
        "REDEFINES",
        "PIC",
        "PICTURE",
        "VALUE",
        "VALUES",
        "OCCURS",
        "REDEFINES",
        "RENAMES",
        "INDEXED",
        "BY",
        "USAGE",
        "COMP",
        "COMP-1",
        "COMP-2",
        "COMP-3",
        "COMP-5",
        "BINARY",
        "DISPLAY",
        "DISPLAY-1",
        "PACKED-DECIMAL",
        "SIGN",
        "SYNC",
        "SYNCHRONIZED",
        "JUSTIFIED",
        "GLOBAL",
        "EXTERNAL",
        "FILLER",
    ],
    "storage":[
        "LOCAL-STORAGE SECTION",
        "WORKING-STORAGE SECTION"
    ],
    "configuration":[
        "CONFIGURATION SECTION"
    ],
    "common_clauses":[
            "FROM",
            "INTO",
            "IN",
            "OF",
            "THROUGH",
            "THRU",
            "RETURNING",
            "USING",
            "ASCENDING",
            "DESCENDING",
            "KEY",
            "INVALID",
            "AT",
            "END"
    ],
    "Literals":[
            "SPACE",
            "SPACES",
            "ZERO",
            "ZEROS",
            "ZEROES",
            "HIGH-VALUE",
            "HIGH-VALUES",
            "LOW-VALUE",
            "LOW-VALUES",
            "QUOTE",
            "QUOTES",
    ],
    "Copybooks":[
        "COPY",
        "REPLACING",
    ],
    "conditions":[
        "AND",
        "OR",
        "NOT",
        "IS",
        "EQUAL",
        "GREATER",
        "LESS",
        "THAN",
    ],
    "Flow_control":[
            "IF",
            "ELSE",
            "END-IF",
            "EVALUATE",
            "WHEN",
            "END-EVALUATE",
            "PERFORM",
            "END-PERFORM",
            "UNTIL",
            "VARYING",
            "GO",
            "TO",
            "GOBACK",
            "STOP",
            "RUN",
            "EXIT",
            "CONTINUE",
            "NEXT",
            "SENTENCE",
    ],
    "File_control":[
            "SELECT",
            "ASSIGN",
            "ORGANIZATION",
            "ACCESS",
            "MODE",
            "SEQUENTIAL",
            "INDEXED",
            "RELATIVE",
            "LINE",
            "FILE-STATUS",
            "FD",
            "SD",
    ],
    "Program_definition":[
        "PROGRAM-ID",
        "AUTHOR",
        "INSTALLATION",
        "DATE-WRITTEN",
        "DATE-COMPILED",
        "REMARKS",
    ],
    "Statements":[
        "MOVE",
        "ADD",
        "SUBTRACT",
        "MULTIPLY",
        "DIVIDE",
        "COMPUTE",
        "INITIALIZE",
        "ACCEPT",
        "DISPLAY",
        "CALL",
        "CANCEL",
        "OPEN",
        "READ",
        "WRITE",
        "REWRITE",
        "DELETE",
        "START",
        "CLOSE",
        "STRING",
        "UNSTRING",
        "INSPECT",
        "SEARCH",
        "SEARCH-ALL",
        "SORT",
        "MERGE",
        "RELEASE",
        "RETURN",
    ]

}


















   

def context_detection(line):
    pass

def confidence_score(line,window_size=None,start_line=None):
    pass

def validation_pipline():
    pass

def line_analysis(page_lines):
    line_new = []
    for line in page_lines:
        line_score = 0

        line_attributes = []


        line_text = line["text"]
        normalised_line_text = line_text.upper()

        variable_name_pattern = r'\b[A-Z][A-Z0-9-]{2,}\b'
        cobolt_structure_pattern = r'^(?!.*DIVISION)(?!.*PIC)(?!.*VALUE).*?\s+[0-9]+$'
        line_start = line_text[:2]
        last = r'\.\n$'

        if line_text.isupper() and len(line_text) > 2 :

            line_attributes.append("line all upper")
            line_score+=20


        if line_start.isdigit() :
            line_attributes.append("line start with digit")
            line_score+=10


        for key in COBOL_FEATURES.keys():
            for value in COBOL_FEATURES[key]:



                normalise_search = re.search(f"^{value}$",normalised_line_text)

                if normalise_search != None:
                    line_score+=30
                    line_attributes.append("line containes words of interest")
  



        match_t = re.match(cobolt_structure_pattern,line_text )     
        if match_t:
                line_attributes.append("line matches cobult convntion")
                line_score+=10

                if match_t.group() not in COBOL_FEATURES :
                    if re.match(variable_name_pattern,line_text):
                        line_attributes.append("potential variable ")
                        line_score+=5
                        if "-" in match_t.group():
                            line_attributes.append("word of interest contains hyphen")
                        LS
                        line_score+=5

        if re.match(last,line_text) :
            line_attributes.append("ending match")
            line_score+=15

                

        line["line score"] = line_score
        line["attributes"] = line_attributes

        if line_score > 30:
            print(line)
        line_new.append(line)
        
            
            



                

        
    with open("line_text.txt","a") as f:
            for line in line_new:
                f.write(f"{line}")
   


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
            page_texts.append(page_text)

        return page_texts


            

def cobolPdfHandler():
    page = pdfplummer_cobol_handler()
    page_lines = line_elemnt_extraction(page)
    line = line_analysis(page_lines)
    print(line)



cobolPdfHandler()



