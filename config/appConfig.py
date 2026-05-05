import os 
import dotenv
dotenv.load_dotenv()
class Settings:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    MODEL_NAME = os.getenv("MODEL_NAME")
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", "1024"))

    #NISP
    NISP_API = os.getenv("NISP_API")

    #ChromoDB
    CHROMO_API_KEY = os.getenv("Chromo_DB_API_KEY")
    TENENT = os.getenv("Tenant")
    CHROMO_DB = os.getenv("Chromo_DB")
    VULNERABILITY_Collection = os.getenv("COLLECTION")
    
    URL = os.getenv("DATABASE_URL")
    



settings = Settings()