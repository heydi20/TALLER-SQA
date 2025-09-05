import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from ..models import Pokemon

API_URL = "https://pokeapi.co/api/v2/pokemon?limit=1300"
BATCH_SIZE = 100  # para bulk_create

def get_pokemons():
    response = requests.get(API_URL)
    if response.status_code != 200:
        print(f"ERROR AL OBTENER LOS POKEMONS: {response.status_code}")
        return []
    return response.json()["results"]  # lista de dicts con name y url

def fetch_pokemon_detail(poke):
    """Obtiene detalle de un pokémon individual"""
    try:
        response = requests.get(poke["url"], timeout=10)
        if response.status_code != 200:
            return None
        detail = response.json()
        return Pokemon(
            name=detail["name"],
            height=detail["height"],
            weight=detail["weight"],
            sprites=detail["sprites"]["front_default"] or ""
        )
    except Exception as e:
        print(f"Error al cargar {poke['name']}: {e}")
        return None

def load_pokemons():
    # Limpiar tabla antes de cargar
    Pokemon.objects.all().delete()

    pokemons = get_pokemons()
    to_create = []

    # Usamos ThreadPoolExecutor para peticiones paralelas
    with ThreadPoolExecutor(max_workers=20) as executor:
        future_to_poke = {executor.submit(fetch_pokemon_detail, poke): poke for poke in pokemons}
        for i, future in enumerate(as_completed(future_to_poke), 1):
            result = future.result()
            if result:
                to_create.append(result)
            if i % 50 == 0:
                print(f"Cargados {i}/{len(pokemons)} pokémon...")

    # Guardamos en SQLite en batches para no saturar
    for i in range(0, len(to_create), BATCH_SIZE):
        Pokemon.objects.bulk_create(to_create[i:i+BATCH_SIZE])

    return f"{len(to_create)} pokemons cargados"
