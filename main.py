from requests import get
import time
from random import random
from bs4 import BeautifulSoup

base_url = "https://auto.ria.com/uk/search/?indexName=auto%252Corder_auto%252Cnewauto_search&city.id%5B0%5D=10&region.id%5B0%5D=10&page="
cars = []
pg = 0

while pg != 10:
    url = f"{base_url}{pg}"
    r = get(url)
    soup = BeautifulSoup (r.text, "html.parser")
    cars_data = soup.find_all("a", class_="link product-card horizontal")
    if cars_data != []:
        cars.extend(cars_data)
        time.sleep(1 + (random() * (9 - 5)))
    else:
        print("empty")
        break
    pg += 1

print(len(cars))

with open("A:/py_practice/autoRia_parser/output_dir/output_file.txt", "w", encoding="utf-8") as f:
    for el in cars:
        normalized_text = f"""link: {"https://auto.ria.com" + el.attrs.get("href")}
car: {el.find("div", {"class":"common-text size-16-20 titleS fw-bold mb-4"}).text}
price: {el.find("span", {"class":"common-text titleM c-green"}).text} {el.find("span", {"class":"common-text body"}).text}"""
        if el.select_one("p[class*=footnote]") is not None:
            normalized_text = normalized_text + f"\ndescription: {el.select_one("p[class*=footnote]").text}"
        f.write(f"{normalized_text}\n{"__"*50}\n")