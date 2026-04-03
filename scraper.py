import requests
from bs4 import BeautifulSoup

def scrape_books(url):
    items = []

    rating_map = {
        "One":1, "Two":2, "Three":3, "Four":4, "Five":5
    }

    for i in range(1, 6):  # first 5 pages for testing
        url = f"http://books.toscrape.com/catalogue/page-{i}.html"
        
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        articles = soup.select("article.product_pod")
        print(f"Page {i}: {len(articles)} items")

        for article in articles:
            title = article.find("h3").find("a")["title"]
            price = article.select_one("p.price_color").text.replace("£", "")
            rating_class = article.select_one("p.star-rating")["class"][1]
            rating = rating_map.get(rating_class, 0)

            items.append({
                "title": title,
                "price": price,
                "rating": rating
            })

    return items