import requests

class ExploradorPokeAPI:          # ¡Tu guía para explorar el mundo Pokémon!
    def __init__(self, url):
        self.url_pokedex = url

    def obtener_datos_pokemon(self):        # ¡Aventúrate en la PokéAPI y descubre secretos evolutivos!
        try:
            respuesta = requests.get(self.url_pokedex, timeout=10)
            respuesta.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"¡Oh no! El Professor Oak no pudo conectar con la PokéAPI: {e}")
            return None

        try:
            return respuesta.json()
        except ValueError:
            print("¡Algo salió mal! Los datos de Pokémon llegaron corruptos.")
            return None