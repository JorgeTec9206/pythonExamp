import requests
import argparse

from bs4 import BeautifulSoup
from urllib.parse import urljoin

parser = argparse.ArgumentParser(description='Web scraper to check SEO for a given URL.')
parser.add_argument('url', type=str, help='The URL of the website to scrape')
args = parser.parse_args()
url = args.url

headers = {
    'User-Agent': 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Googlebot/2.1; +https://www.google.com/bot.html) Chrome/131.0.0 Safari/537.36'
}
response = requests.get(url, headers=headers)

if response.status_code == 200:
    print('La peticion fue exitosa')
    soup = BeautifulSoup(response.text, 'html.parser')

    print(f"\033[34mRevisando la pagina: {url}\033[0m")
    print("\n SEO Basico:")

    titulo_pagina = soup.title.string

    if titulo_pagina:
        print(f" - Titulo de la pagina: {titulo_pagina} (Longitud: {len(titulo_pagina)} caracteres)")
        if len(titulo_pagina) < 70:
            print("\033[32mEl titulo tiene la longitud adecuada.\033[0m")
        else:
            print("\033[31mEl titulo tiene la longitud DEMASIADO largo.\033[0m")
    else:
        print("\033[33m - Titulo de la pagina: No encontrado\033[0m")


    titulos_h1 = [titulo.string for titulo in soup.find_all('h1')]
    if not titulos_h1:
        print("\033[33m - No se encontraron etiquetas H1.\033[0m")
    elif len(titulos_h1) == 1:
        print(f" - Etiqueta H1 encontrada: {titulos_h1[0]}")
    else:
        print(f"\033[31m - Se encontraron {len(titulos_h1)} etiquetas H1. Debería haber solo una.\033[0m")
        for idx, h1 in enumerate(titulos_h1, start=1):
            print(f"   {idx}. {h1}")

