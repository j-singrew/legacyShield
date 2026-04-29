from config import appConfig, logConfig,exception
from google import genai

log_message = logConfig.log_message
CustomException = exception.MyCustomException

try:
    log_message("Google GenAI client initialized")
    client = genai.Client()

except Exception as e:
    log_message(f"Error occurred while initializing Google GenAI client: {e}")
    raise CustomException("Gemini API initialization error") from e


def gemini_Api(contents:str) -> str:
    """
    
    Calls the Google GenAI API to generate content based on the provided input.
    Args:
        contents (str): The input content for which to generate a response.
    Returns:
        str: The generated content from the Google GenAI API or an error message if an exception occurs.

    Raises:
        Exception: If there is an error during the API call, it will be caught and logged, and an error message will be returned.
        CustomException: If there is a specific error related to the Gemini API, a CustomException will be raised with a relevant message.
    """
    try:
        response =  client.models.generate_content(
            model=appConfig.MODEL_NAME,
            contents=contents
        )
        log_message("Content generated using Google GenAI")
        return response.text
    
    except Exception as e:
        log_message(f"Error occurred while generating content: {e}")
        raise CustomException("Gemini API content generation  failed") from e
    


