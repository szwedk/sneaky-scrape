import requests
from bs4 import BeautifulSoup

search_url = "https://www.nsf.gov/awardsearch/simpleSearchResult"
params = {
    "queryText": "Unitree",
    "ActiveAwards": "true"
}

response = requests.get(search_url, params=params)
soup = BeautifulSoup(response.text, 'html.parser')

# Extract awards details
for result in soup.find_all("div", class_="award-results"):
    title = result.find("h2").text.strip()
    university = result.find("span", class_="institution").text.strip()
    print(f"{title} at {university}")