import  chromadb
from legacyShield.config import appConfig

client = chromadb.CloudClient(
    api_key=appConfig.CHROMO_API_KEY,
    tenant=appConfig.TENENT,
    database=appConfig.CHROMO_DB
)
