from config import  logConfig,exception
from src.ingestion import Legacy_ingestion
log_message = logConfig.log_message
CustomException = exception.MyCustomException

def reports(raw_cobol):

    r = Legacy_ingestion.analyse_cobol_code(raw_cobol)
    return r




