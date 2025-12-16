import requests
from bs4 import BeautifulSoup

url = 'https://books.toscrape.com/'
respuesta = requests.get(url)

if respuesta.status_code == 200:
    soup = BeautifulSoup(respuesta.text, 'html.parser')

genres = []

genre_section = soup.find("ul", class_="nav nav-list").find("ul")

for li in genre_section.find_all("li"):
    genre = li.get_text(strip=True)
    if genre != "Books":   
        genres.append(genre)

print("Géneros encontrados:")
print()
for g in genres:
    print("-", g)

libros = soup.find_all('article', class_='product_pod')
print()
print("Libros de la primera pagina:")
print()

for libro in libros:
        nombre_libro = libro.h3.a['title']
        print("-", nombre_libro)

print()
print("Imagenes de cada libro:")
print()

for libro in libros:
     imagen = libro.find('div', class_='image_container').img['src']
     link = "https://books.toscrape.com/" + imagen.replace("../", "")
     print("-", link)