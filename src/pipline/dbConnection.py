from sqlalchemy import create_engine
from config import appConfig
from sqlalchemy.orm import sessionmaker

engine = create_engine(appConfig.settings.URL)

def currentSession():
    return sessionmaker(bind=engine)

session = currentSession()
