from config import logConfig,exception

log_message = logConfig.log_message
CustomException = exception.MyCustomException

def normalise(data:dict):
    data_dict = [data]
    print(data)
    for dataset in data_dict:
        for vuln in dataset["vulnerabilities"]:
            cve = vuln["cve"]
            cve_id = cve["id"]
            language = cve["descriptions"][0]['lang']
            description = cve["descriptions"][0]["value"]
            source = 
            




            print(cve_id ,language,description)
        






