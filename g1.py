import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime

# Headers (simula navegador)
headers = {
    'User-Agent': 'Mozilla/5.0',
    'Accept-Language': 'pt-BR,pt;q=0.9'
}

url = "https://g1.globo.com/"

response = requests.get(url, headers=headers)

if response.status_code != 200:
    print("Erro ao acessar o site:", response.status_code)
    exit()

soup = BeautifulSoup(response.text, 'html.parser')

# ----------------------------
# CATEGORIAS
# ----------------------------
categorias = []

menu_items = soup.select('a')

for item in menu_items:
    texto = item.text.strip()
    link = item.get('href')

    if texto and link and len(texto) < 30:
        categorias.append({
            "nome": texto,
            "link": link
        })

# ----------------------------
# NOTÍCIAS
# ----------------------------
noticias = []

cards = soup.select('a')

for card in cards:
    titulo = card.text.strip()
    link = card.get('href')

    if titulo and link and len(titulo) > 30:
        noticias.append({
            "titulo": titulo,
            "link": link,
            "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

# ----------------------------
# REMOVER DUPLICADOS
# ----------------------------
noticias_unicas = []
titulos_vistos = set()

for n in noticias:
    if n['titulo'] not in titulos_vistos:
        titulos_vistos.add(n['titulo'])
        noticias_unicas.append(n)

# ----------------------------
# SALVAR CSV
# ----------------------------
df = pd.DataFrame(noticias_unicas)
df.to_csv("noticias_g1.csv", index=False, encoding="utf-8-sig")

print(f"{len(noticias_unicas)} notícias salvas com sucesso!")