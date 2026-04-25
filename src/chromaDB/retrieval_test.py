from config import appConfig, logConfig,exception
from src.api import  ChromoDB

log_message = logConfig.log_message
CustomException = exception.MyCustomException

client = ChromoDB.client
collection_name = appConfig.settings.VULNERABILITY_Collection

collection = client.get_collection(name=collection_name)

def retrieval():
    return (collection.query(
        query_texts=["BuildDisk program on NeXT systems before 2.0 does not prompt users for the root password, which allows local users to gain root privileges."],
        n_results=1
    ))



