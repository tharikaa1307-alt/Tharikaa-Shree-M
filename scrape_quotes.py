import requests
from bs4 import BeautifulSoup
import pandas as pd

all_data = []
base_url = "http://quotes.toscrape.com/page/{}/"

page = 1
while True:
    response = requests.get(base_url.format(page))
    if response.status_code != 200:
        break  # Stop if page not found

    soup = BeautifulSoup(response.text, 'html.parser')
    quotes = soup.select("div.quote")

    if not quotes:
        break

    for quote in quotes:
        text = quote.select_one("span.text").get_text(strip=True)
        author = quote.select_one("small.author").get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in quote.select("div.tags a.tag")]

        all_data.append({
            'Quote': text,
            'Author': author,
            'Tags': ', '.join(tags)
        })

    print(f"Scraped Page {page}")
    page += 1

# Save to CSV
df = pd.DataFrame(all_data)
df.to_csv("scraped_quotes.csv", index=False)
print("✅ Scraping complete. Data saved to scraped_quotes.csv")
