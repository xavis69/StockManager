import json
import os


ARCHIVO = "inventario.json"


def cargar_inventario():

    if os.path.exists(ARCHIVO):

        try:
            with open(ARCHIVO, "r", encoding="utf-8") as archivo:
                inventario = json.load(archivo)

            print("Inventario cargado correctamente.")
            return inventario

        except (json.JSONDecodeError, OSError):
            print("Error al cargar el inventario.")
            return []

    else:
        print("No existe un inventario previo. Se creará uno nuevo.")
        return []


def guardar_inventario(inventario):

    try:
        with open(ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump(inventario, archivo, indent=4, ensure_ascii=False)

        print("Inventario guardado correctamente.")

    except OSError:
        print("Error al guardar el inventario.")