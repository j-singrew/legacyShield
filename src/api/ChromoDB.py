import  chromadb
from config.appConfig import settings
from config import logConfig,exception

log_message = logConfig.log_message
CustomException = exception.MyCustomException

app = settings

try:
    log_message("initialising CloudClient configurations")
    client = chromadb.CloudClient(
        tenant=app.TENENT,
        database=app.CHROMO_DB,
        api_key=app.CHROMO_API_KEY
    )
except Exception as e:
    log_message(f"initialising CloudClient configurations err: {e}")
    raise CustomException("chromodb Cloud client failed") from e

