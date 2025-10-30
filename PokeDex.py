from reques import ExploradorPokeAPI
from Grafo import ArbolEvolutivo
from Detective import DetectivePokemon

def aventura_pokemon():
    print("¡Bienvenide Entrenador Pokémon! ")
    print("=" * 50)
    id_evolucion = input("Elige un Pokémon de la Pokédex Regional (1-151): ")      
    url_pokedex = f"https://pokeapi.co/api/v2/evolution-chain/{id_evolucion}/"

    # ¡Llamando al Professor Oak para obtener datos!
    profesor_oak = ExploradorPokeAPI(url_pokedex)
    datos_pokemon = profesor_oak.obtener_datos_pokemon()
    if not datos_pokemon:
        print("No se pudieron obtener los datos de la Pokédex. ¡Intenta de nuevo!")
        return

    # ¡Construyendo el árbol evolutivo!
    arbol_evoluciones = ArbolEvolutivo()
    arbol_evoluciones.construir_linea_evolutiva(datos_pokemon["chain"])

    # ¡Revelando la cadena evolutiva secreta!
    print("\n ¡CADENA EVOLUTIVA DESCUBIERTA!")
    print("=" * 50)
    arbol_evoluciones.mostrar_arbol_evolutivo()

    # Identificando al Pokémon base
    pokemon_base = datos_pokemon["chain"]["species"]["name"]
    print(f"\n Pokémon inicial en esta línea: {pokemon_base.capitalize()}")

    # Obteniendo todos los Pokémon en esta línea evolutiva
    familia_pokemon = sorted(arbol_evoluciones.linea_evolutiva.keys())

    # ¡Usando al Detective Pokémon para investigar!
    detective_pikachu = DetectivePokemon()
    
    if detective_pikachu.busqueda_binaria_pokedex(familia_pokemon, pokemon_base):
        evoluciones_posibles = arbol_evoluciones.linea_evolutiva.get(pokemon_base, [])

        if evoluciones_posibles:
            print(f"\n {pokemon_base.capitalize()} puede evolucionar a:")
            for evolucion in evoluciones_posibles:
                requisitos = arbol_evoluciones.obtener_requisitos_evolucion(pokemon_base, evolucion)
                print(f"   → {evolucion.capitalize()}")
                print(f"      Necesita: {', '.join(requisitos)}")
        else:
            print(f"\n💎 {pokemon_base.capitalize()} es un Pokémon único (¡No evoluciona!)")

    else:
        print(f"\n {pokemon_base.capitalize()} no aparece en esta línea evolutiva... ¡qué misterio!")

# ¡Iniciando la aventura Pokémon!
if __name__ == "__main__":
    aventura_pokemon()