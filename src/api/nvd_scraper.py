import requests
import os

NISP_API = os.getenv("NISP_API")
url = "https://services.nvd.nist.gov/rest/json/cves/2.0"

headers = {
    "apiKey": NISP_API
}

params = {
    "resultsPerPage": 100
}

res = requests.get(url, headers=headers, params=params)
data = res.json()
print(data)

