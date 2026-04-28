from config import appConfig, logConfig,exception
from src.api import  ChromoDB

log_message = logConfig.log_message
CustomException = exception.MyCustomException

client = ChromoDB.client
collection_name = appConfig.settings.VULNERABILITY_Collection

try:    
    log_message("Attempting to get colection")
    collection = client.get_collection(name=collection_name)
    log_message("collection retrieved")
except Exception as e:
    log_message("Collection retrieval failure")
    log_message("Collection failure error:",e)
    raise CustomException("Collection retrieval failure ") from e





try:
    log_message("Entering function knowledge_base_builder")
    def knowledge_base_builder(records):

        log_message("Attempting to add record to collection")
        try:
            collection.add(
                ds = records["ids"],
                documents = records["docs"],
                metadatas= records["metas"]
            )
            log_message("record added successfully")
            return "collection added successfull"
    
        except Exception as e:
            log_message("Attempting to add record to collection failed")
            log_message(f"Attempting to add record to collection failed as {e}")
            raise CustomException("Failed to add record to collection") from e

except Exception as e:
    log_message("Failed to enter function knowledge_base_builder")
    raise CustomException("Failed to enter function knowledge_base_builder ") from e




















    

