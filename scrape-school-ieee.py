import requests
from bs4 import BeautifulSoup

query = "unitree go1"
url = f"https://ieeexplore.ieee.org/search/searchresult.jsp?newsearch=true&queryText={query}"
headers = {'User-Agent': 'Mozilla/5.0'}

res = requests.get(url, headers=headers)
soup = BeautifulSoup(res.text, 'html.parser')
print(soup.prettify())  # Start from here to extract paper metadata