import requests
from bs4 import BeautifulSoup

# BBC article link
url = "https://www.bbc.com/news/articles/clygpxq4113o"

response = requests.get(url)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    # Get title safely
    title_tag = soup.find("h1")

    if title_tag:
        title = title_tag.get_text()
    else:
        title = "Title not found"

    # Get article paragraphs
    paragraphs = soup.select("article p")

    article = ""

    for p in paragraphs:
        article += p.get_text() + "\n"

    print("TITLE:")
    print(title)

    print("\nARTICLE:\n")
    print(article)

else:
    print("Failed to load page")