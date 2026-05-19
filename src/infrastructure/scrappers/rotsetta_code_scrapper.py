import numbers as np 
from bs4 import BeautifulSoup
import requests


#https://realpython.com/beautiful-soup-web-scraper-python/

url_prefix = "https://rosettacode.org/"


url_sufix ="#COBOL"


seed_url_1 = "https://rosettacode.org/wiki/Category:COBOL#References"
seed_url_2 = "https://rosettacode.org/wiki/Category:COBOL?pagefrom=Integer+sequence#mw-pages"
seed_url_3 = "https://rosettacode.org/wiki/Category:COBOL?pagefrom=Van+Eck+sequence#mw-pages"

page_urls = [seed_url_1, seed_url_2, seed_url_3]
headers = {
    "User-Agent": "RosettaCodeScraper/1.0 (contact: hello@strivasoftware.co.za)"
}

seeds = []  

def seed_url_handler():
    seeds = []  
    for url in page_urls:

        response = requests.get(url, headers=headers)
        seeds.append(response.text)
    
    return seeds

def seed_url_parser(seed_html):
    extracted_urls = []
    for seed in seed_html:

        soup = BeautifulSoup(seed,'html.parser')

        cat = soup.find('div',class_="mw-category mw-category-columns")

        for li in  cat.find_all('div',class_="mw-category-group"):
            
            a = li.find('a')

            if a:
                url = a["href"]
                extracted_urls.append(url)

    return extracted_urls

def code_extraction(url_list):
    pass





seed_test = seed_url_handler()
url_extraction_test = seed_url_parser(seed_test)


new_url = f"{url_prefix}{url_extraction_test[0]}{url_sufix}"
resq = requests.get(new_url ,headers=headers)

print(repr.text)






#<prev>