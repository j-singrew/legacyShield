import os 
from ..prompt_template import SouthAfrica_COBOL_prompt_template as  vulnerability
from config import appConfig, logConfig,exception
CustomException = exception.MyCustomException
from langchain_google_genai import ChatGoogleGenerativeAI

log_message = logConfig.log_message

model_name= os.getenv("MODEL_NAME")


try:
    model = ChatGoogleGenerativeAI(
    
    model=model_name,

    max_tokens=appConfig.MAX_TOKENS,

    timeout=30,

    max_retries=2,

    )


    log_message("ChatGoogleGenerativeAI model initialized successfully")
except Exception as e:
    log_message(f"Error occurred while initializing ChatGoogleGenerativeAI model: {e}")
    raise CustomException("ChatGoogleGenerativeAI model initialization failed") from e

def analyze_cobol_code(cobol_code:str) -> str:
    """
    Analyzes the provided COBOL code for potential vulnerabilities using the Google GenAI API.

    Args:
        cobol_code (str): The COBOL code to be analyzed.
    Returns:
        str:The return value is the  response from the model after processing the input message.
    
    Raises:
        Exception: If there is an error during the API call, it will be caught and logged, and an error message will be returned.
        CustomException: If there is a specific error related to the Gemini API, a CustomException will be raised with a relevant message.
    """
    messages = [{"role": "system", "content": vulnerability.COBOL_Vulnerability_Analyst , "role": "user", "content": cobol_code}]
    log_message("Created messages for Google GenAI API invocation")
    try:
        log_message("Invoking Google GenAI API to analyze COBOL code for vulnerabilities")
        ai_msg = model.invoke(messages)    
        log_message("Successfully received response from Google GenAI API")
        return ai_msg.content
    except Exception as e:
        log_message(f"Error occurred while generating content: {e}")
        raise CustomException("Gemini API content generation failed") from e    
    
COBOL_CODE = """
       IDENTIFICATION DIVISION.
       PROGRAM-ID. BROKEN1

       ENVIRONMENT DIVISION
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT STUDENT-FILE ASSIGN TO \"students.dat\"

       DATA DIVISION
       FILE SECTION.
       FD STUDENT-FILE
       01 STUDENT-RECORD
           05 STUDENT-ID     PIC 9(5)
           05 STUDENT-NAME   PIC A(20)

       WORKING-STORAGE SECTION
       01 WS-TOTAL        PIC 9(4)
       01 EOF             PIC X VALUE 'N'

       PROCEDURE DIVISION
       BEGIN.
           OPEN INPUT STUDENT-FILE
           PERFORM READ-STUDENT UNTIL EOF = 'Y'
           CLOSE STUDENT-FILE
           STOP RUN

       READ-STUDENT.
           READ STUDENT-FILE
               AT END
                   MOVE 'Y' TO EOF
           DISPLAY STUDENT-NAME
           ADD 1 TO WS-TOTAL
"""

ai_c = analyze_cobol_code(COBOL_CODE)
print(ai_c)