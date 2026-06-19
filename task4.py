import requests
from bs4 import BeautifulSoup
import csv

base_url = "http://books.toscrape.com/catalogue/page-{}.html"

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

with open("products.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Product Name", "Price", "Rating"])

    page = 1

    while True:
        url = base_url.format(page)
        response = requests.get(url)
        response.encoding = "utf-8"

        soup = BeautifulSoup(response.text, "html.parser")
        products = soup.find_all("article", class_="product_pod")

        if len(products) == 0:
            break

        for product in products:
            name = product.h3.a["title"]

            price_text = product.find("p", class_="price_color").text
            price_text = price_text.replace("Â", "").replace("£", "").strip()
            price = float(price_text)

            rating_class = product.find("p", class_="star-rating")["class"]
            rating = rating_map.get(rating_class[1], 0)

            writer.writerow([name, price, rating])

        print(f"Scraped page {page}")
        page += 1

print("Done! Data saved to products.csv")