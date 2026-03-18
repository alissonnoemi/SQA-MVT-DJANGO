import requests
from ..models import Product

API_URL = "https://fakestoreapi.com/products"

def get_products() -> list[Product]:
    response = requests.get(API_URL)
    if response.status_code != 200:
        print(f"Error al obtener los productos: {response.status_code}")
        return []
    return response.json()

def load_products():
    if Product.objects.count():
        return "Productos ya cargados"
    products = get_products()
    for product in products:
        del product["category"]
        del product["rating"]
        Product.objects.create(**product)
    return f"{len(products)} productos cargados exitosamente"


