from config import logConfig, exception,appConfig
from src.infrastructure.vulnerability_scrapper import nvd_scraper
from src.dataCleaning import clean_nvd_records
from src.pipline import  vulnerability_loader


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
    chromo_data,db_data = clean_nvd_records.data_cleaning(clr)
    log_message("End data_cleaning") 
    load_db = vulnerability_loader.loadVulnerability(db_data)
    print(load_db)






    """
    [CHROMO DB UPLOAD depricate pipline]

    log_message("Running knowledge_base_builder")
    ChromoDB_input = chromo_functions.knowledge_base_builder(chromo_data)
    log_message("End knowledge_base_builder")
    retrieval = chromo_functions.retrieval()
    log_message("retrieval")
    """




    

    

 
    



if __name__ == "__main__":
    main()