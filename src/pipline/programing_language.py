from src.pipline import dbConnection
from config import  logConfig,exception
from src.models import models

log_message = logConfig.log_message
CustomException = exception.MyCustomException

ProgrammingLanguage = models.ProgrammingLanguageCode

def languageCodeHandler(language_code):
    pass

def loadProgrammingLanguage(lanugage_code, code_language):

    session = dbConnection.session

    try:
        log_message("db session started")
        language = languageCodeHandler(code_language)

        





