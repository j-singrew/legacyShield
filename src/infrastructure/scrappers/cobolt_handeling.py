import pdfplumber
import re

# ============================================================================
# CODE COLLECTION PIPELINE
# ============================================================================

# STEP 1: Group Strong Lines
# --------------------------
# Group consecutive strong lines into candidate code blocks.

# STEP 2: Retrieve OCR Lines
# --------------------------
# Retrieve the OCR text and metadata for each line in every group.

# STEP 3: Build Code Snippets
# ---------------------------
# Combine grouped lines into a single code snippet while preserving
# page number, line numbers and reading order.

# STEP 4: Collect Local Context
# -----------------------------
# Collect neighbouring lines before and after each snippet to provide
# additional context for later processing.

# STEP 5: Merge Related Snippets (Optional)
# -----------------------------------------
# Merge nearby snippets when they are likely part of the same logical
# code block but were separated during line grouping.

# STEP 6: Prepare Snippet Metadata
# --------------------------------
# Record information required for downstream processing, such as:
# - page number
# - start line
# - end line
# - number of lines
# - bounding box
# - OCR confidence

# STEP 7: Return Candidate Snippets
# ---------------------------------
# Return a collection of fully assembled code snippets ready for
# language detection, classification and further analysis.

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
CATEGORY_WEIGHTS = {

    "divisions":40,

    "sections":30,

    "data":20,

    "Statements":20,

    "Flow_control":20,

    "Program_definition":35,

    "sql":40,

    "storage":30,

    "File_control":30,

    "common_clauses":5,

    "conditions":5,

    "Literals":5,
}

DOCUMENTATION_WORDS = [
    "STATEMENT",
    "CLAUSE",
    "PHRASE",
    "DESCRIPTION",
    "FORMAT",
    "SYNTAX",
    "EXAMPLE",
    "RULE",
    "RULES",
    "CHAPTER",
    "SECTION",
    "PAGE",
    "INDEX",
]

def context_detection(line):
    pass

def code_snippet_reconstruction(code_groups,line):

    pages = code_groups.keys()
    for page_number in pages:
        for list in code_groups[page_number]:

                page_line = [x for x in line if x["page number"] == page_number]

                c = len(list)

                temp_text_recon = []
                for i in range(0,c):
                    line_index_text = page_line
                    temp_text_recon.append(line_index_text[i].get("text"))
                print("temp",temp_text_recon)
                print()
                
                







def line_grouping(page_lines):

    page_groups ={}

    current_group = []
    current_page = None

    for line in strong_lines:
        page = line["page number"]
        index = line["line index"]

        if current_page is None:
            current_page  = page
            current_group = [index]
            continue
        if page == current_page and index == current_group[-1] + 1:
            current_group.append(index)
        else:

            page_groups.setdefault(current_page,[]).append(current_group)
            current_page = page 
            current_group = [index]

    if current_group:
        page_groups.setdefault(current_page, []).append(current_group)
    return page_groups






def line_analysis(page_lines):
     
    FEATURE_LOOKUP = {}

    
    for category,words in COBOL_FEATURES.items():
        for word in words:
            FEATURE_LOOKUP[word] = category
    for text in page_lines:
        line_attributes = []
        score = 0
        doc_score = 0
        word_tokens = 0
        number_tokens = 0


        features=[]
        line_text = text["text"]


        if re.match(r'^\s*(01|03|05|07|09|10|15|20|25|30|35|40|45|49|66|77|88)\b', line_text):
            score += 20
            features.append("level_number")
        tokens = re.findall(r"[A-Z0-9-]+",line_text )
        match = re.match(r'^(01|05|10|15|20|25|30|35|40|45|49|66|77|88)\b', line_text)

        if match:
            score += 20

        tokens_length = len(tokens)
        print(tokens)
        print("token length",tokens_length)

        feature_index ={}


        
        for token in tokens:
            #print("line text last ",line_text[-2:])
            if token.upper() in DOCUMENTATION_WORDS:
                doc_score+=1


            numbers = len(re.findall(r'\b\d+\b', line_text))

        

            if token.isdigit():
                number_tokens += 1
            else:
                word_tokens += 1

            if tokens[-1].isdigit() == True:
                score -= 20

            if numbers >=1 and doc_score>1>=1:
               score -= (doc_score * 15) + (numbers * 5)

            if line_text.endswith(".\n"):
                line_attributes.append("ends_with_period")
                score += 5

            cat = FEATURE_LOOKUP.get(token)

            if cat:
                feature_index[category] =  feature_index.get(cat,0)+1

            for cat,count in feature_index.items():
                score += CATEGORY_WEIGHTS[cat] * count

            ratio = number_tokens / len(tokens)

            if score >70:
                print(line_text)
                print("score",score)
        print("ratio",ratio)


            

            







            



            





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
    la = line_analysis(page_lines)
    print(la)
    """
    symatic_analysis  = line_grouping(strong_lines)
    snipper_creator =  code_snippet_reconstruction(symatic_analysis,strong_lines)
    """

    



cobolPdfHandler()



