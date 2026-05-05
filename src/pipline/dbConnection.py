from sqlalchemy import create_engine
from config import appConfig
from sqlalchemy.orm import sessionmaker

engine = create_engine(appConfig.settings.URL)


Session= sessionmaker(bind=engine)

session = Session()
