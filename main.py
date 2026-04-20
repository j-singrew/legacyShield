from config import logConfig, exception
from src.api import nvd_scraper
from src.dataCleaning import clean_nvd_records
from  src.chromaDB import knowledge_builder
log_message = logConfig.log_message
CustomException = exception.MyCustomException

def main():
    log_message("Running nvd_scraper")
    data = nvd_scraper.nvd_scraper()
    log_message("End nvd_scraper")
    cls =  clean_nvd_records.data_exctraction(data)
    cleaning = clean_nvd_records.data_cleaning(cls)
    print(cleaning)
    

 
    



if __name__ == "__main__":
    main()