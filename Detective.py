class DetectivePokemon:  # ¡Clase especializada en encontrar Pokémon en la Pokédex!
    
    def busqueda_binaria_pokedex(self, pokedex_ordenada, pokemon_buscado):
        izquierda, derecha = 0, len(pokedex_ordenada) - 1

        while izquierda <= derecha:
            medio = (izquierda + derecha) // 2
            pokemon_medio = pokedex_ordenada[medio]

            if pokemon_medio == pokemon_buscado:
                print(f"    ¡{pokemon_buscado.capitalize()} encontrado en la Pokédex!")
                return True
            elif pokemon_medio < pokemon_buscado:
                izquierda = medio + 1
            else:
                derecha = medio - 1

        print(f"    {pokemon_buscado.capitalize()} no está en esta línea evolutiva")
        return False