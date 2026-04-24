from config import logConfig, exception,appConfig
import requests

log_message = logConfig.log_message
CustomException = exception.MyCustomException

app = appConfig.settings.NISP_API

def nvd_scraper()-> dict:
    log_message("Initialising function call to nvd_scraper()")
    try:
        log_message("Executing NISP API request")
        NISP_API = app
        url = "https://services.nvd.nist.gov/rest/json/cves/2.0"

        headers = {
            "apiKey": NISP_API
        }

        params = {
            "resultsPerPage": 10
        }


        res = requests.get(url, headers=headers, params=params)
        data = res.json()
        log_message("Ending NISP API request")
        return data
    except Exception as e:
        log_message(f"Error occurred while fetching NISP data: {e}")
        raise CustomException("NISP API content fetching failed") from e

