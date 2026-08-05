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

"""
def expand_region(regions, la):

    for page_number, page_regions in regions.items():



        page_lines = [x for x in la if x["page number"] == page_number]

        # -------------------------------------------------
        # Build list of lines already owned by weak regions
        # -------------------------------------------------
        owned_lines = set()

        for score, start, end in page_regions:
            for line in range(start, end + 1):
                owned_lines.add(line)

        owned_lines = sorted(owned_lines)



        # ======================================================
        # Search every line NOT inside a weak region
        # ======================================================

        cobol_mode = False
        non_cobol_count = 0
        cobol_regions = {}
        

        for line in page_lines:

            idx = line["line index"]

            if idx in owned_lines:
                continue

            # ---------------------------------------
            # Strong COBOL indicator
            # ---------------------------------------
            strong = (
                line["score"] >= 50
                or "sections" in line["feature index"]
                or "Statements" in line["feature index"]
            )

            # ---------------------------------------
            # Weak COBOL indicator
            # ---------------------------------------
            weak = (
                line["score"] >= 20
                or len(line["feature"]) > 0
            )

            # ---------------------------------------
            # Begin COBOL discovery
            # ---------------------------------------
            if not cobol_mode and strong:

                cobol_mode = True
                non_cobol_count = 0
                cobol_region = [line]

                continue

            # ---------------------------------------
            # Continue inside COBOL
            # ---------------------------------------
            if cobol_mode:

                if weak:

                    cobol_region.append(line)
                    non_cobol_count = 0

                    print(line)

                else:

                    non_cobol_count += 1

                    # allow a few weak lines
                    if non_cobol_count <= 2:
                        cobol_region.append(line)

                    # terminate block
                    if non_cobol_count >= 3:



                        start = cobol_region[0]["line index"]
                        end = cobol_region[-1]["line index"]

        

                        cobol_mode = False
                        non_cobol_count = 0
                        cobol_region = []


        # ----------------------------------------------------
        # Handle page ending while still inside COBOL
        # ----------------------------------------------------
        if cobol_mode and cobol_region:



            start = cobol_region[0]["line index"]
            end = cobol_region[-1]["line index"]

   
            if page_number not in cobol_regions:
                cobol_regions[page_number] = []

            cobol_regions[page_number].append(cobol_region.copy())

    return cobol_regions
"""


def create_regions(page_lines):
        regions = {}
        pages = set(line["page number"] for line in page_lines)

    #for page_number in pages:

     

        page_number =750

        temp_page_line = [x for x in page_lines if x["page number"] == page_number]
        temp_high_score = [x for x in temp_page_line if x["score"] <= 0]
        """
        if len(temp_high_score) == 0:
            continue
        """
        
   
        start = temp_high_score[0]["line index"]
        end = start


        regions[page_number] = []

        for line in temp_high_score[1:]:
            current = line["line index"]

            if current == end +1:
                end =current

            else:

                if page_number in regions.keys():
                    difference = end - start
                    regions[page_number].append((difference ,start,end))
                    start =current
                    end=current


        return regions

   


def line_analysis(page_lines):
     
    FEATURE_LOOKUP = {}
    line = []

    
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
        feature_description = {}
        line_text = text["text"]


        if re.match(r'^\s*(01|03|05|07|09|10|15|20|25|30|35|40|45|49|66|77|88)\b', line_text):
            score += 20
            features.append("level_number")
        tokens = re.findall(r"[A-Z0-9-]+",line_text )
        match = re.match(r'^(01|05|10|15|20|25|30|35|40|45|49|66|77|88)\b', line_text)

        if match:
            score += 20   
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
                features.append(token)
                feature_description[cat]  = True
        
                
            for cat,count in feature_index.items():
                score += CATEGORY_WEIGHTS[cat] * count
  

            ratio = number_tokens / len(tokens)

        text["ratio"] = ratio
        text["score"] = score
        text["feature"] =  features
        text["feature index"] = feature_description

        line.append(text)
    return line
        
        
            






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
    regions = create_regions(la)
    print("regions",regions)
    regionExpansion = expand_region(regions,la)
    print(regionExpansion)



    

    



cobolPdfHandler()



