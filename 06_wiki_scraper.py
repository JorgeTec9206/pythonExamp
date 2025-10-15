from bs4 import BeautifulSoup
from urllib.parse import urljoin
import requests

def scrape_url(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Googlebot/2.1; +https://www.google.com/bot.html) Chrome/131.0.0 Safari/537.36'
    }

    response = requests.get(url, headers=headers)

    print(response.status_code)

    if response.status_code == 200:
        print('La peticion fue exitosa')
        
        soup = BeautifulSoup(response.text, 'html.parser')
    
        #extraer todos los titutlos h1
        #titulos = [titulo.string for titulo in soup.find_all('h1')]
        #extraer enalces

        #enlaces = [urljoin(url, enlace.get('href')) for enlace in soup.find_all('a')]
        #print(enlaces)

        #all_text = soup.get_text()
        #print(all_text)

        #content_text = soup.find('div', {'id': 'mw-content-text'}).get_text()
        #print(content_text)
        #extraer el open graph image
        og_image = soup.find('meta', property='og:image')
        if og_image:
            print(og_image['content'])
        else:
            print("No se encontró la imagen")


scrape_url('https://midu.dev')