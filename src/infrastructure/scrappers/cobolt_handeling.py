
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

def confidence_score(line,window_size,start_line=None):
    pass


def cobolt_handler():
    split = []
    f = open("file.txt", "r") 
    for line in f:
        split.append(line)
        print(line)
    return split



d = cobolt_handler()
