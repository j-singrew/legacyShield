from config import appConfig, logConfig,exception
from src.api import  ChromoDB

log_message = logConfig.log_message
CustomException = exception.MyCustomException

client = ChromoDB.client
collection_name = appConfig.settings.VULNERABILITY_Collection

collection = client.get_collection(name=collection_name)



def knowledge_base_builder(records):



    collection.add(
        ids = records["ids"],
        documents = records["docs"],
        metadatas= records["metas"]
    )

    return "collextion added successfull"
















    

