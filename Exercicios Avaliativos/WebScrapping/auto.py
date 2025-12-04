import requests as rq
import bs4
import os

url = "https://www.flickr.com" 
links = []

conteudo = rq.get(url)
conteudo.raise_for_status()
arqSoup = bs4.BeautifulSoup(conteudo.text, "html.parser")

imgs = arqSoup.find_all("img")

for img in imgs:
    src = img.get("src")
    if src:
        links.append(src)

print(f"{len(links)} Imagens encontradas!")

os.makedirs("imagens_baixadas", exist_ok=True)

for i, link in enumerate(links):
    try:
        r = rq.get(link)
        r.raise_for_status()

        filename = f"imagens_baixadas/img_{i}.jpg"

        with open(filename, "wb") as f:
            f.write(r.content)

        print(f"[OK] img_{i}.jpg")
    except:
        print(f"[ERRO] ao baixar {link}")
        
print("Concluído!")







