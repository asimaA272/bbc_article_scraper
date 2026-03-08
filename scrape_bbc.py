import requests
from bs4 import BeautifulSoup

# BBC article link
url = "https://www.bbc.com/news/articles/clygpxq41l3o"

# Request website
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Get title
title = soup.find("h1").get_text()

# Get article paragraphs
paragraphs = soup.find_all("p")

article = ""
for p in paragraphs:
    article += p.get_text() + "\n"

print("TITLE:")
print(title)

print("\nARTICLE:\n")
print(article)