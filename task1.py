import requests
from bs4 import BeautifulSoup 

url = "http://quotes.toscrape.com"
response = requests.get(url)

soup = BeautifulSoup(response.text,"html.parser")

quotes = soup.find_all("div",class_="quote")

print("Einstein Ouotes")

