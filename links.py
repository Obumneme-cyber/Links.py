from http.client import responses

import  requests
from bs4 import BeautifulSoup

url = ("http://zero.webappsecurity.com")

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

links = soup.find_all("a")

print("===== LINKS FOUND ======")

for link in links:
    print(link.get("href"))
print("===== END OF LINKS ======")

print(f"Status code: {response.status_code}")
print(f"Total links found: {len(links)}")