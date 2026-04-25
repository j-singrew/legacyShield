import  chromadb
from config.appConfig import settings

app = settings

client = chromadb.CloudClient(
    tenant=app.TENENT,
    database=app.CHROMO_DB,
    api_key=app.CHROMO_API_KEY
)
