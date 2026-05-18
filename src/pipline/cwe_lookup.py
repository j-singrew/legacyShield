
from src.pipline.dbConnection  import session
from config import  logConfig,exception
from src.models.models import Vulnerability,CWE,CWEVulnerabilityLink
from sqlalchemy import text


log_message = logConfig.log_message
CustomException = exception.MyCustomException

def cwe_flatten(cwe_memmory):
    cve_item =  []
    for item in cwe_memmory:
        cve_id = item.get("cve_id", [])
        cve_item.extend(cve_id)
    return cve_item

def cwe_lookup(cve_item_id):
    try:
         
        output = (
            session.query(Vulnerability)
            .filter(Vulnerability.CVE_id.in_(cve_item_id))
            .all()
        )

        return output



    except Exception as e:
        log_message(f"Error in cwe_lookup: {str(e)}")
        raise CustomException(f"Error in cwe_lookup: {str(e)}")

    
def cwe_handler(cwe_in_memory):
    cve_item_id = cwe_flatten(cwe_in_memory) 
    lookup = cwe_lookup(cve_item_id)

    if lookup == None or lookup == []:
        log_message("No matching CVE records found for the provided CWE data.")
        return None
    
    for record in lookup:
        
        for item in cwe_in_memory:

            if record.CVE_id not in item.get("cve_id", []):
                continue

            vul_id = record.vulnerability_id
            cwe_id = item.get("cwe_id")

            if not cwe_id:
                log_message(f"No CWE ID found for CVE ID: {record.CVE_id}")
                continue

            vul = session.get(Vulnerability, vul_id)
            if not vul:
                log_message(f"No Vulnerability record found for vulnerability_id: {vul_id}")
                vul = Vulnerability(vulnerability_id=vul_id)
                session.add(vul)
            
            cwe = session.get(CWE, cwe_id)

            if not cwe:
                cwe = CWE(
                cwe_id=cwe_id,
                cwe_name=item.get("weakness_name"),
                cwe_description=item.get("cwe_description"),
                cwe_consequence=item.get("cwe_consequence"),
                cwe_mitigation=item.get("cwe_mitigation"),
                )
                session.add(cwe)  
            if cwe not in vul.cwes:
                vul.cwes.append(cwe)
    session.commit()
    return "lookup successful"


                

                    








    








