import  chromadb
from chromadb.config import DEFAULT_TENANT ,DEFAULT_DATABASE,Settings


client  = chromadb.PersistentClient(
    path="./chromaDb",
    settings=Settings(),
    tenant=DEFAULT_TENANT,
    database=DEFAULT_DATABASE,
)

