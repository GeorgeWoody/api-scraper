import requests
from bs4 import BeautifulSoup


# 1.- Definir URL a extraer precios y profuctos (scraping) Falabella Smart TV's 
url = "https://www.falabella.com/falabella-cl/category/cat7190148/Smart-TV"

# 2.- Hacer la peticion HTTP simulando un navegador 
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

response = requests.get(url, headers=headers)

# 3.- Verificar si la respuesta fue existosa

if response.status_code == 200:
    print("Html obtenido con exito")
else:
    print(f"Error: {response.status_code}")
