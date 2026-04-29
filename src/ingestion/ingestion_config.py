import os 
from config import  logConfig,exception

CustomException = exception.MyCustomException
from langchain_google_genai import ChatGoogleGenerativeAI

log_message = logConfig.log_message

model_name= os.getenv("MODEL_NAME")

def GoogleGenerativeAI():
    try:
        model = ChatGoogleGenerativeAI(
    
        model=model_name,

        max_tokens=os.getenv("MAX_TOKENS"),

        timeout=30,

        max_retries=2,

        )
        log_message("ChatGoogleGenerativeAI model initialized successfully")
        return model
    
    except Exception as e:
        log_message(f"Error occurred while initializing ChatGoogleGenerativeAI model: {e}")
        raise CustomException("ChatGoogleGenerativeAI model initialization failed") from e



GeminiAPI = GoogleGenerativeAI()