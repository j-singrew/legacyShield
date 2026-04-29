from Infrastructure.vector_db import knowledge_builder
from config import logConfig, exception
from Infrastructure.vulnerability_scrapper import nvd_scraper
from src.dataCleaning import clean_nvd_records
from  Infrastructure.vector_db import retrieval_test
from  src.pipline import piplines

log_message = logConfig.log_message
CustomException = exception.MyCustomException

def main():
    log_message("Running nvd_scraper")
    data = nvd_scraper.nvd_scraper()
    log_message("End nvd_scraper")
    log_message("Running data_extraction")
    clr =  clean_nvd_records.data_exctraction(data)
    log_message("End data_extraction")
    log_message("Running data_cleaning")
    chromo_data = clean_nvd_records.data_cleaning(clr)
    log_message("End data_cleaning")   
    log_message("Running knowledge_base_builder")
    ChromoDB_input = knowledge_builder.knowledge_base_builder(chromo_data)

    log_message("End knowledge_base_builder")
    retrieval = retrieval_test.retrieval()
    log_message("retrieval")
    #path = ""
    #pipline = piplines.Cobolpipline(path)

    

    

 
    



if __name__ == "__main__":
    main()