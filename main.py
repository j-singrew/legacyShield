from config import logConfig, exception
from src.api import nvd_scraper
from src.dataCleaning import clean_nvd_records
from  src.chromaDB import knowledge_builder,retrieval_test

log_message = logConfig.log_message
CustomException = exception.MyCustomException

def main():
    log_message("Running nvd_scraper")
    data = nvd_scraper.nvd_scraper()
    log_message("End nvd_scraper")
    clr =  clean_nvd_records.data_exctraction(data)
    chromo_data = clean_nvd_records.data_cleaning(clr)
    
    ChromoDB_input = knowledge_builder.knowledge_base_builder(chromo_data)

    retrieval = retrieval_test.retrieval()
    print("RETRIEVAL: ",retrieval)

    

    

 
    



if __name__ == "__main__":
    main()