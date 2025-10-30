<!-- README mejorado en español -->
# 🎮 Pokémon Explorer

¡Bienvenido! Este pequeño proyecto en Python permite explorar cadenas evolutivas y buscar Pokémon en la Pokédex (Generación I) usando datos de la PokeAPI.

## 📚 Contenido
- [Características](#-caracter%C3%ADsticas)
- [Requisitos e instalación](#-requisitos-e-instalaci%C3%B3n)
- [Uso](#-uso)
- [Estructura del proyecto](#-estructura-del-proyecto)
- [Ejemplo rápido](#-ejemplo-r%C3%A1pido)
- [Contribuir](#-contribuir)
- [Licencia y notas](#-licencia-y-notas)

## ✨ Características
- Búsqueda eficiente (búsqueda binaria en la Pokédex local).
- Construcción y recorrido de líneas evolutivas (estructura tipo grafo/árbol).
- Conexión con la PokeAPI para obtener datos reales.
- Manejo básico de errores en peticiones HTTP.

## ⚙️ Requisitos e instalación

Requisitos mínimos:
- Python 3.8+
- Conexión a internet para consultas a la PokeAPI (opcional si ya tienes datos locales)

Instalación rápida:

```powershell
# (desde PowerShell en Windows)
python -m pip install --user requests

# Ejecutar la aplicación principal
python PokeDex.py
```

Nota: si tu entorno usa `venv` actívalo antes de instalar paquetes.

## 🚀 Uso

Al ejecutar `PokeDex.py` el programa pedirá un ID de Pokémon (por ejemplo, 1 para Bulbasaur). El flujo general:

1. Se obtiene la información desde PokeAPI o desde datos locales.
2. Se construye la cadena/árbol evolutivo del Pokémon solicitado.
3. Se muestra la línea evolutiva y los requisitos (nivel, objeto, amistad, hora, etc.).

## 🗂 Estructura del proyecto

- `PokeDex.py` — Aplicación principal / punto de entrada.
- `Detective.py` — Lógica de búsqueda (p. ej. búsqueda binaria en la lista de nombres).
- `Grafo.py` — Construcción y manejo de líneas evolutivas (estructura tipo grafo/árbol).
- `reques.py` — Módulo para conectar con la PokeAPI y parsear respuestas.
- `readme.md` — Documentación (este archivo).

## 📌 Ejemplo rápido

Flujo de ejemplo (Bulbasaur ID=1):

```
Elige un Pokémon (1-151): 1

¡CADENA EVOLUTIVA DESCUBIERTA!
[Bulbasaur] ---(Level 16)---> [Ivysaur]
[Ivysaur] ---(Level 32)---> [Venusaur]

Bulbasaur encontrado en la Pokédex.
```

## 🛠 Cómo está organizado el código (breve)

- Detective.py: contiene una función/clase para búsqueda binaria en una lista ordenada de nombres.
- Grafo.py: representa relaciones de evolución y métodos para construir/recorrerlas.
- reques.py: encapsula las peticiones `requests.get(...)` y el manejo de errores.

Sugerencia: mantener las listas de nombres en minúsculas y ordenadas para la búsqueda binaria.

## 🤝 Contribuir

Las aportaciones son bienvenidas. Flujo sugerido:

1. Haz fork del repositorio.
2. Crea una rama para tu característica: `feature/mi-mejora`.
3. Haz commits claros y descriptivos.
4. Abre un Pull Request describiendo los cambios.

Por favor añade tests mínimos si tocas lógica de búsqueda o construcción de grafos.

## 📄 Licencia y notas

Proyecto con fines educativos. Los datos son provistos por PokeAPI (https://pokeapi.co/).

---

Si quieres, puedo:

- Añadir un ejemplo de test unitario para la búsqueda binaria.
- Mejorar los mensajes de la CLI para soportar nombres además de IDs.

Dime qué prefieres que haga a continuación y lo implemento.
