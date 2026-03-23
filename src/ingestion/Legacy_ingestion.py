import os 

from prompt_templates import SouthAfrica_COBOL_prompt_template as  vulnerability
from config import logConfig,config,exception
CustomException = exception.MyCustomException
from langchain_google_genai import ChatGoogleGenerativeAI

log_message = logConfig.log_message

model_name=os.getenv("GOOGLE_MODEL")
model_name=config.getenv("GOOGLE_MODEL")

try:
    model = ChatGoogleGenerativeAI(
    
    model=model_name,

    max_tokens=config.MAX_TOKENS,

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
    messages = [{"role": "system", "content": vulnerability.vulnerability_prompt}, {"role": "user", "content": cobol_code}]
    log_message("Created messages for Google GenAI API invocation")
    try:
        log_message("Invoking Google GenAI API to analyze COBOL code for vulnerabilities")
        ai_msg = model.invoke(messages)    
        log_message("Successfully received response from Google GenAI API")
        return ai_msg.content
    except Exception as e:
        log_message(f"Error occurred while generating content: {e}")
        raise CustomException("Gemini API content generation failed") from e    