import requests
from bs4 import BeautifulSoup
from os.path import join
import numpy
import pickle

BASE = "https://www.matterhackers.com"
URL = "https://www.matterhackers.com/store/c/PLA"

product_number = 0
limit = 10000000

def parse_collection(url):
    """ Go to this collection and recursively parse additionaly collections and products. """
    print("collection -", url)
    if product_number >= 100:
        return []
    out = []
    page = requests.get(url)
    soup = BeautifulSoup(page.content, "html.parser")
    for collection in soup.find_all("a", class_="collection-meta"):

        out.extend(
            parse_collection(BASE + collection["href"])
        )

    for product in soup.find_all("a", class_="product-meta"):
        out.append(
            parse_product(BASE + product["href"])
        )
        break

    return out

def parse_product(url):
    """ Go to this product and compile data."""
    global product_number
    product_number += 1
    if product_number > limit:
        return ""
    page = requests.get(url)
    soup = BeautifulSoup(page.content, "html.parser")
    description = soup.find("div", class_ = "product-content").text
    print(description)
    return description




products = parse_collection(URL)
pickle.dump(products, open("filement_descriptions.pickle", "wb"))



