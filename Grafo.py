# ¡Construye el árbol genealógico de tus Pokémon favoritos!
class ArbolEvolutivo:
    def __init__(self):
        self.linea_evolutiva = {}
        self.requisitos_evolucion = {}  # Nuevo: almacena los requisitos de evolución

    def construir_linea_evolutiva(self, cadena_evolucion):  # ¡Descubre cómo evolucionan tus Pokémon!
        if not cadena_evolucion:
            return

        pokemon_actual = cadena_evolucion["species"]["name"]
        proximas_evoluciones = []
        
        # Extraer información de evoluciones y sus requisitos
        for evo in cadena_evolucion["evolves_to"]:
            pokemon_evolucion = evo["species"]["name"]
            proximas_evoluciones.append(pokemon_evolucion)
            
            # Obtener los detalles de evolución
            detalles_evolucion = self._obtener_requisitos_evolucion(evo)
            clave_evolucion = f"{pokemon_actual}->{pokemon_evolucion}"
            self.requisitos_evolucion[clave_evolucion] = detalles_evolucion

        self.linea_evolutiva[pokemon_actual] = proximas_evoluciones

        for evolucion in cadena_evolucion["evolves_to"]:
            self.construir_linea_evolutiva(evolucion)

    def _obtener_requisitos_evolucion(self, datos_evolucion):
        """Extrae los requisitos específicos para evolucionar"""
        requisitos = []
        
        # Verificar diferentes tipos de requisitos de evolución
        detalles = datos_evolucion.get("evolution_details", [])
        
        for detalle in detalles:
            # Nivel
            if detalle.get("min_level"):
                requisitos.append(f"Level {detalle['min_level']}")
            
            # Objeto (en inglés)
            if detalle.get("item") and detalle["item"]:
                objeto = detalle["item"]["name"].replace("-", " ").title()
                requisitos.append(objeto)
            
            # Movimiento
            if detalle.get("known_move") and detalle["known_move"]:
                movimiento = detalle["known_move"]["name"].replace("-", " ").title()
                requisitos.append(f"Know {movimiento}")
            
            # Tipo de movimiento
            if detalle.get("known_move_type") and detalle["known_move_type"]:
                tipo_movimiento = detalle["known_move_type"]["name"].title()
                requisitos.append(f"{tipo_movimiento}-type move")
            
            # Hora del día
            if detalle.get("time_of_day"):
                hora = detalle["time_of_day"].title()
                requisitos.append(f"During {hora}")
            
            # Amistad
            if detalle.get("min_happiness"):
                requisitos.append(f"Happiness {detalle['min_happiness']}+")
            
            # Belleza
            if detalle.get("min_beauty"):
                requisitos.append(f"Beauty {detalle['min_beauty']}+")
            
            # Intercambio
            if detalle.get("trade_species") and detalle["trade_species"]:
                requisitos.append("Trade")
            elif detalle.get("trigger") and detalle["trigger"]["name"] == "trade":
                requisitos.append("Trade")

        # Si no hay requisitos específicos, usar el trigger por defecto
        if not requisitos and detalles:
            trigger = detalles[0].get("trigger", {}).get("name", "unknown")
            if trigger and trigger != "level-up":
                requisitos.append(trigger.replace("-", " ").title())

        return requisitos if requisitos else ["Level up"]

    def mostrar_arbol_evolutivo(self, pokemon=None, visitados=None):
        if visitados is None:
            visitados = set()

        if pokemon is None and self.linea_evolutiva:
            pokemon = list(self.linea_evolutiva.keys())[0]

        if pokemon in visitados:
            return
        visitados.add(pokemon)

        evoluciones = self.linea_evolutiva.get(pokemon, [])
        for evolucion in evoluciones:
            clave_evolucion = f"{pokemon}->{evolucion}"
            requisitos = self.requisitos_evolucion.get(clave_evolucion, ["Level up"])
            
            print(f" [{pokemon.capitalize()}] ---(Evoluciona a)---> [{evolucion.capitalize()}] ✨")
            print(f"    Requisitos: {', '.join(requisitos)}")
            self.mostrar_arbol_evolutivo(evolucion, visitados)

        if not evoluciones:
            print(f" [{pokemon.capitalize()}] es la forma final (¡No evoluciona más!)")

    def obtener_requisitos_evolucion(self, pokemon_actual, pokemon_evolucion):
        """Obtiene los requisitos específicos para una evolución"""
        clave = f"{pokemon_actual}->{pokemon_evolucion}"
        return self.requisitos_evolucion.get(clave, ["Level up"])