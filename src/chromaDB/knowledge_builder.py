from config import appConfig, logConfig,exception
from src.api import  ChromoDB

log_message = logConfig.log_message
CustomException = exception.MyCustomException

client = ChromoDB.client
collection = appConfig.settings.VULNERABILITY_Collection

def knowledge_base_builder(records):

    print("records",records)




    collection.add(
        

    )















    

