from config import logConfig, exception
import requests
import os

log_message = logConfig.log_message
CustomException = exception.MyCustomException

def nvd_scraper()-> dict:
    log_message("Initialising function call to nvd_scraper()")
    try:
        log_message("Executing NISP API request")
        NISP_API = os.getenv("NISP_API")
        url = "https://services.nvd.nist.gov/rest/json/cves/2.0"

        headers = {
            "apiKey": NISP_API
        }

        params = {
            "resultsPerPage": 500
        }


        res = requests.get(url, headers=headers, params=params)
        data = res.json()
        log_message("Ending NISP API request")
        return data
    except Exception as e:
        log_message(f"Error occurred while fetching NISP data: {e}")
        raise CustomException("NISP API content fetching failed") from e

