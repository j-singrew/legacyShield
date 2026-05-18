
from src.pipline.dbConnection  import session
from config import  logConfig,exception
from src.models.models import Vulnerability
from sqlalchemy import text


log_message = logConfig.log_message
CustomException = exception.MyCustomException

def cwe_flatten(cwe_memmory):
    cve_item =  []
    for item in cwe_memmory:
        cve_id = item.get("cve_id", [])
        cve_item.extend(cve_id)
    return cve_item

def cwe_refactor(cwe_id_arr,cwe_in_memory):
    cve_ids = cwe_flatten(cwe_in_memory) 
    object_list = []
    try:
        for cwe in cwe_id_arr:
            if cwe in cwe_in_memory:
                #must get nested object
    


        
    except Exception as e:
        log_message(f"Error in cwe_lookup: {str(e)}")
        raise CustomException(f"Error in cwe_lookup: {str(e)}")
        
def cwe_lookup(cwe_in_memory):
    cve_id = cwe_flatten(cwe_in_memory) 
    try:
         
        output = (
            session.query(Vulnerability)
            .filter(Vulnerability.CVE_id.in_(cve_id))
            .all()
        )
        return output 



    except Exception as e:
        log_message(f"Error in cwe_lookup: {str(e)}")
        raise CustomException(f"Error in cwe_lookup: {str(e)}")

    





