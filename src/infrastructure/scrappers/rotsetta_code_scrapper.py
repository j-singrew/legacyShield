import numbers as np
from turtle import heading 
from bs4 import BeautifulSoup
import requests

"""
url_prefix - Target website url
url_sufix -The Language 
"""
url_prefix = "https://rosettacode.org/"
url_sufix ="#COBOL"

seed_url_1 = "https://rosettacode.org/wiki/Category:COBOL#References"
seed_url_2 = "https://rosettacode.org/wiki/Category:COBOL?pagefrom=Integer+sequence#mw-pages"
seed_url_3 = "https://rosettacode.org/wiki/Category:COBOL?pagefrom=Van+Eck+sequence#mw-pages"

page_urls = [seed_url_1, seed_url_2, seed_url_3]
headers = {
    "User-Agent": "RosettaCodeScraper/1.0 (contact: hello@strivasoftware.co.za)"
}



def base_urls_handler():
    """
        Format the Rosetta Code URLs by combining the base URL with the header values.

        Returns:
            list[str]: A list of formatted Rosetta Code URLs.
    """
    seeds = []  
    for url in page_urls:

        response = requests.get(url, headers=headers)
        seeds.append(response.text)
    
    return seeds

def base_url_parser(base_urls:list[str]):
    """
    Args:
        base_urls: Cobult page urls

    Function:
        Extract cobult from within page between html class tags


    Returns:
        list[str]:list of extracted cobult code


    
    """
    html_parser = []
    for url in base_urls:

        soup = BeautifulSoup(url,'html.parser')

        category = soup.find('div',class_="mw-category mw-category-columns")

        for li in  category.find_all('div',class_="mw-category-group"):
            
            a = li.find_all('a')

            if a:
                for link in a:
                    url = link["href"]
                    html_parser.append(url)

    return html_parser

def cobult_extraction(url_list:list[str]):
    """
    Args:
        list[str]  :

    
    """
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
    """
    function:
        Main entry point

    Return:
        Returns extracted cobult code 
    """
    base_urls = base_urls_handler()
    url_html_extraction = base_url_parser(base_urls)
    code_extraction = cobult_extraction(url_html_extraction)

    return code_extraction
