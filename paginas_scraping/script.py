import requests
from bs4 import BeautifulSoup

url = "https://dockerlabs.es"
respuesta = requests.get(url)

if respuesta.status_code == 200:
    soup = BeautifulSoup(respuesta.text,'html.parser')

    maquinas = soup.find_all('div', onclick=True)
    conteo_maquinas = 1

    autores = set()

    for maquina in maquinas:
        onclick_text = maquina['onclick']
        autor = onclick_text.split("'")[7]
        autores.add(autor)
        nombre_maquina = onclick_text.split("'")[1]
        conteo_maquinas += 1

    print("=" * 25)
    print(f"Autores encontrados:")
    print("=" * 25)
    for autor in autores:
        print(autor)

    for maquina in maquinas:
        onclick_text = maquina['onclick']
        nombre = onclick_text.split("'")[1]
        dificultad = onclick_text.split("'")[3]
        autor = onclick_text.split("'")[7]
        print(f"Nombre: {nombre} --> Dificultad: {dificultad} --> Autor: {autor}")

    print("=" * 40)
    print(f"El conteo de maquinas encontradas es {conteo_maquinas}")
    print("=" * 40)
else:
    print(f"Hubo un error al hacer la peticion: {respuesta.status_code}")