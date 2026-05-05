from src.infrastructure.vector_db.client_config import Chromo_client,collection
from config import appConfig, logConfig,exception

log_message = logConfig.log_message
CustomException = exception.MyCustomException

client = Chromo_client
collections = collection

#example retrieval 
def retrieval():
    return (collections.query(
        query_texts=["BuildDisk program on NeXT systems before 2.0 does not prompt users for the root password, which allows local users to gain root privileges."],
        n_results=1
    ))

def knowledge_base_builder(records):
    try:
        collections.add(
            ids = records["ids"],
            documents = records["docs"],
            metadatas= records["metas"]
        )
        log_message("record added successfully")
        return "collection added successfull"
    
    except Exception as e:
        log_message("Attempting to add record to collection failed")
        log_message(f"Attempting to add record to collection failed as {e}")
        raise CustomException("Failed to add record to collection") from e

