from config import logConfig,exception

log_message = logConfig.log_message
CustomException = exception.MyCustomException
"""
validation layer (cvss range, required fields)
enum normalization (severity mapping)
safe defaults for missing values
list handling for patterns
deduplication step

"""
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




