from bs4 import BeautifulSoup
import requests

url = "https://www.apple.com/mx/shop/buy-mac/macbook-air"
headers = {
    'User-Agent': 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Googlebot/2.1; +https://www.google.com/bot.html) Safari/537.36'
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    print('La peticion fue exitosa')
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    title_tag = soup.title
    #if title_tag:
    #    print(f"El título de la página es: {title_tag.text}")

    products = soup.find_all(class_='rc-productselection-item')
    for product in products:
        name = product.find(class_='list-title').text
        price = product.find(class_='rc-prices-fullprice').text
        print(f"Producto: {name}, Precio: {price} \n\n")
