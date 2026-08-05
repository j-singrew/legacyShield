import  chromadb
from config.appConfig import settings
from config import logConfig,exception

log_message = logConfig.log_message
CustomException = exception.MyCustomException
app = settings

"""
chromoDB client configurations 

"""

def ChromoApi():
    try:
        log_message("initialising CloudClient configurations")
        client = chromadb.CloudClient(
            tenant=app.TENENT,
            database=app.CHROMO_DB,
            api_key=app.CHROMO_API_KEY
        )
        return client

    except Exception as e:
        log_message(f"initialising CloudClient configurations err: {e}")
        raise CustomException("chromodb Cloud client failed") from e




def get_collection():  
    try:
        log_message("Attempting to get colection")
        collection_name = app.VULNERABILITY_Collection
        collection = Chromo_client.get_collection(name=collection_name)
        return collection
    except Exception as e:
        log_message("Collection retrieval failure")
        log_message("Collection failure error:",e)
        raise CustomException("Collection retrieval failure ") from e

Chromo_client = ChromoApi()
collection = get_collection()
