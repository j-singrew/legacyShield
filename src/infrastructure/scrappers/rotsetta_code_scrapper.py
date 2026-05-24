import numbers as np
from turtle import heading 
from bs4 import BeautifulSoup
import requests


url_prefix = "https://rosettacode.org/"
url_sufix ="#COBOL"
seed_url_1 = "https://rosettacode.org/wiki/Category:COBOL#References"
seed_url_2 = "https://rosettacode.org/wiki/Category:COBOL?pagefrom=Integer+sequence#mw-pages"
seed_url_3 = "https://rosettacode.org/wiki/Category:COBOL?pagefrom=Van+Eck+sequence#mw-pages"

page_urls = [seed_url_1, seed_url_2, seed_url_3]
headers = {
    "User-Agent": "RosettaCodeScraper/1.0 (contact: hello@strivasoftware.co.za)"
}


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
            
            a = li.find_all('a')

            if a:
                for link in a:
                    url = link["href"]
                    extracted_urls.append(url)

    return extracted_urls

def code_extraction(url_list):
    url_code = []

    for url in url_list:
        new_url = f"{url_prefix}{url}{url_sufix}"
        resq = requests.get(new_url ,headers=headers)
        cobol = BeautifulSoup(resq.text,'html.parser')
         
        desc_tag = cobol.find('p')

        desc = desc_tag.get_text(strip=True) if desc_tag else None




        if  cobol.find('div',class_="mw-highlight mw-highlight-lang-cobol mw-content-ltr")!= None:
            try:
                code  = code = cobol.find('div',class_="mw-highlight mw-highlight-lang-cobol mw-content-ltr").text
                url_code.append({"description":desc,"code":code})    

                print(url_code)

            except Exception as e:
                print(f"Error extracting code from {new_url}: {e}")
                pass
    
    return url_code







def scrapper():
    seed_test = seed_url_handler()
    url_extraction_test = seed_url_parser(seed_test)
    code_extraction = code_extraction(url_extraction_test)

    return code_extraction
