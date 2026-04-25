from config import logConfig,exception

log_message = logConfig.log_message
CustomException = exception.MyCustomException

def invalid_record(cve_id,message,error_item=None):
    invalid_records.append({"id":cve_id,"reason":message,"Error_item":error_item})

def data_exctraction(data):
    data_dict = [data]
    results = []
    for dataset in data_dict:

        for vuln in dataset.get("vulnerabilities",[]):
            cve = vuln.get("cve")

            metrics = cve.get("metrics",{}).get("cvssMetricV2", [])
            cvss = metrics[0] if metrics else {}

            cvss_data = cvss.get("cvssData", {})

            patterns = []
            for node in cve.get("configurations", []):
                for n in node.get("nodes", []):
                    for match in n.get("cpeMatch", []):
                        patterns.append(match.get("criteria"))

            results.append({
                "cve_id": cve.get("id"),
                "language": cve.get("descriptions", [{}])[0].get("lang"),
                "cvss_score": cvss_data.get("baseScore"),
                "severity": cvss.get("baseSeverity"),
                "description": cve.get("descriptions", [{}])[0].get("value"),
                "vulnerable_pattern": patterns,
                "source": cvss.get("source")
            })
    return results

def validate_extracted(record):
    return record["cve_id"] is not None and record["cvss_score"] is not None and record["description"] is not None and record["vulnerable_pattern"] is not None and record["source"] is not None

def prepare_chroma_batch(data_dict):
    ids,docs,metas = [],[],[]

    for dataset in data_dict:
            id = dataset.get("cve_id")

            documents=    f"""
                    Vulnerability: {id}
                    Description: {dataset.get("description")}
                    Severity: {dataset.get("severity")}
                    Pattern: {dataset.get("vulnerable_pattern")}
                    Language: {dataset.get("language")}
            """
            
        

            metadatas={
                "severity": dataset.get("severity"),
                "cvss_score": dataset.get("cvss_score"),
                "source": dataset.get("source")
            }
    

            

            ids.append(id)
            docs.append(documents)
            metas.append(metadatas)
    print(documents)
    print(metas)
    return ids,docs,metas 






invalid_records = []
valid_records = []
"""

NB: Must handle invalid  records

"""
def data_cleaning(data):

    for vul in data:

        if not validate_extracted(vul):
            invalid_record(vul.get("cve_id"),"Invalid cve structure")
            continue

        if not  0 <= vul.get("cvss_score") and vul.get("cvss_score") >= 10:
            invalid_record(vul.get("cve_id"),"cvss_score is incorrect",vul.get("cvss_score"))
            continue
        valid_records.append(vul)

    chroma_ids,chroma_docs,chroma_metas = prepare_chroma_batch(valid_records)
    
    return {"ids":chroma_ids,"docs":chroma_docs,"metas":chroma_metas}







            




        

    





















    

