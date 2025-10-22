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