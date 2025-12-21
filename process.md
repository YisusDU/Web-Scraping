# Práctica m65

## ¿Qué tal practicar?

#### ¡Bienvenidos a la actividad práctica del módulo!

**Objetivo**

El objetivo de esta actividad es que crees un Scraper que extraiga productos.

**Paso a paso:**

* Elige en el sitio web que te gustaría Scrapear (Amazon, Mercadolibre, Linio, etc.)
* Visualiza la vista de listado y encuentra cuál selector te ayudaría a obtener los links a la vista de detalle.
* Ahora ve a la vista de detalle y encuentra los selectores de los datos relevantes que te gustaría extraer.
* Crea el scraper y ponlo a correr para ver qué tal funciona.
* Añade el código de tu proyecto de Github con el nombre “Web Scraping”.
* En un archivo de Word pon el link a tu repositorio y copia y pega el código que creaste en VSCode.

**¿Cómo presentar su entrega?**

Un Word con los siguientes puntos:

* Link a tu repositorio de Github con el Jupyter Notebook
* Copia y pega tu código en el archivo de Word

**Tiempo estimado de resolución: **120 minutos

---

## Comenzando

Dado que deseaba empaquetar los requerimientos de mi scraper, decidí crearlo utilizando un ambiente virtual, que funciona independientemente pero aún necesitamos tener instalados:

- Google Chrome Versión 141.0.7390.108 (Build oficial) (64 bits)
- ChromeDriver la misma version que tu navegador
- Python

### Generando el ambiente virtual e instalando requerimientos

> Nota
>
> Para la ejecución de los scripts del ambiente virtaul, personalmente tengo un bloqueo de powershell por razones de seguridad, el cual desactivo cada que yo estoy trabajando, asi que tambien incluyo el comando para desactivar el bloque en Windows 11

- Desde la consola de VS code, dentro de la carpeta "scraper"

```
powershell -ExecutionPolicy Bypass
python -m venv .venv
.venv\Scripts\Activate
pip install -r requirements.txt
```

- Instalar Google Chrome o ChromeDriver

![1761102217021](image/readme/1761102217021.png)

Link a la documentación de ChromeDirver

- https://developer.chrome.com/docs/chromedriver/get-started?hl=es-419

Link para descargar todas las versiones recientes de google chrome y chromedriver, linux mac, windows

- https://googlechromelabs.github.io/chrome-for-testing/#stable

Yo elegiré esta, la del driver, ya que descargué el navegador desde el sitio común

- https://storage.googleapis.com/chrome-for-testing-public/141.0.7390.78/win64/chromedriver-win64.zip

Link a documentación de chromedriver

- https://developer.chrome.com/docs/chromedriver/get-started?hl=es-419

## Codeando

- \04-practice-m65\scraper\scripts2.py

Naturalmente tomamos de ejemplo lo visto en las lecciones, pero yo particularmente tuve algunos errores con determinados productos que tenían texto adicional en sus precios o la estructura de sus Descripciones era diferente, así que decidí blindar el script para esos casos, pero lo hice en un nuevo archivo, y conservé las dependencias necesaria para ejecutar la libreta de jupiter NB directo en VS code.

```python
from selenium import webdriver
from bs4 import BeautifulSoup
import re # import para regex

#Creo que podemo reemplazar chrome por otro, ver documentación
driver = webdriver.Chrome()

def get_product_list():
    #Usar URL de los productos que quires
    url = "https://www.amazon.com.mx/s?k=gym&__mk_es_MX=%C3%85M%C3%85%C5%BD%C3%95%C3%91&crid=1O758W3GUML12&sprefix=gym%2Caps%2C168&ref=nb_sb_noss_1"
    driver.get(url)
    #si no usamos lxml, podríamos traer html, pero es más util lxml, que es un parser
    soup = BeautifulSoup(driver.page_source, "lxml")
    #Doble click a la clase deseada, copiar y pegar
    a_class = "a-link-normal s-line-clamp-4 s-link-style a-text-normal"
    a_tags = soup.find_all("a", class_=a_class)

    #Ordenamos la info y la hacemos legible
    for a in a_tags:
        title = a.text.replace("\n", "")
        link = a.get("href")
        print("titulo:", title)
        print("link:", link)

        detail_link = "https://www.amazon.com.mx" + link if "https" not in link else link
        get_details(detail_link)
    
        print("\n")


def get_details(url):
    driver.get(url)
    soup = BeautifulSoup(driver.page_source, "lxml")

    price_class = "a-price-whole"
    decimals_price_class = "a-price-fraction"
    price = 0.0
  
#Bloque try except para precio
    try:
        price_text1 = soup.find("span", class_=price_class).text
        price_text2 = soup.find("span", class_=decimals_price_class).text
        price_dirty = f"{price_text1}{price_text2}"
        price = float(price_dirty.replace(",", ""))
    
        
    except (ValueError, AttributeError, IndexError) as e:
        print(f"Error al obtener precio para {url}: {e}")
        print(f"Texto del precio 'No encontrado'")
        price = 0.0
    except Exception as e:
        print(f"Error inesperado: {e}")
        price = 0.0
    print("price:", price)

    # Bloque try except para description
    description_id = "featurebullets_feature_div"
    description_class = "a-expander-content a-expander-partial-collapse-content"
    description = "No encontrado"  # Inicializar por defecto

    try:
        #  Intenta primero por ID
        id_element = soup.find("div", id=description_id)
        if id_element:  #  Verifica que el elemento exista
            description = id_element.text
            print("Descripción encontrada por ID")
        else:
            #  Si no existe, intenta por clase
            class_element = soup.find("div", class_=description_class)
            if class_element:
                description = class_element.text
                print("Descripción encontrada por clase")
            else:
                print("No se encontró descripción ni por ID ni por clase")

    except (AttributeError, Exception) as e:
        print(f"Error al obtener descripción para {url}: {e}")
        description = "No encontrado"

    print("description:", description)

#Llamamos la función
get_product_list()

#Cerramos el driver
driver.close()
```

### Ejecutando el script

Solo basta con hacer click en el boton de play de VS code

![1761102994312](image/readme/1761102994312.png)

## Extra

Añadí el ChromeDriver al repositorio para ahorrar tiempo al momento de descargarlo y que es muuuy ligero
