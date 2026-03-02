import json
import os

# -------------------------------------------------------
# Clase Producto
# -------------------------------------------------------
class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self._id = id_producto
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # ----- Getters -----
    def get_id(self):
        return self._id

    def get_nombre(self):
        return self._nombre

    def get_cantidad(self):
        return self._cantidad

    def get_precio(self):
        return self._precio

    # ----- Setters -----
    def set_nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre

    def set_cantidad(self, nueva_cantidad):
        self._cantidad = nueva_cantidad

    def set_precio(self, nuevo_precio):
        self._precio = nuevo_precio

    # ----- Convertir a diccionario para guardar en archivo -----
    def to_dict(self):
        return {
            "id": self._id,
            "nombre": self._nombre,
            "cantidad": self._cantidad,
            "precio": self._precio
        }
# -------------------------------------------------------
# Clase Inventario (cerebro del sistema)
# -------------------------------------------------------
class Inventario:
    def __init__(self, archivo="inventario.json"):
        self.productos = {}          # Diccionario {ID: Producto}
        self.archivo = archivo       # Archivo de persistencia
        self.cargar_datos()          # Cargar al iniciar

    # ---------------------------------------------------
    # Añadir un producto nuevo
    # ---------------------------------------------------
    def agregar_producto(self, producto):
        if producto.get_id() in self.productos:
            print(" ERROR: Ya existe un producto con ese ID.")
        else:
            self.productos[producto.get_id()] = producto
            print("✔ Producto añadido correctamente.")

    # ---------------------------------------------------
    # Eliminar producto por ID
    # ---------------------------------------------------
    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            print("✔ Producto eliminado.")
        else:
            print("❌ ERROR: Producto no encontrado.")

    # ---------------------------------------------------
    # Buscar por nombre
    # ---------------------------------------------------
    def buscar_por_nombre(self, nombre):
        encontrados = [
            p for p in self.productos.values()
            if nombre.lower() in p.get_nombre().lower()
        ]
        return encontrados

    # ---------------------------------------------------
    # Actualizar cantidad o precio
    # ---------------------------------------------------
    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        if id_producto not in self.productos:
            print("❌ ERROR: Producto no encontrado.")
            return

        producto = self.productos[id_producto]

        if nueva_cantidad is not None:
            producto.set_cantidad(nueva_cantidad)

        if nuevo_precio is not None:
            producto.set_precio(nuevo_precio)

        print("✔ Producto actualizado correctamente.")

    # ---------------------------------------------------
    # Mostrar todo el inventario
    # ---------------------------------------------------
    def mostrar_inventario(self):
        if not self.productos:
            print(" Inventario vacío.")
            return

        print("\n Inventario completo:")
        for p in self.productos.values():
            print(f"ID: {p.get_id()} | {p.get_nombre()} | Cant: {p.get_cantidad()} | Precio: {p.get_precio()}")

    # ---------------------------------------------------
    # Guardar en archivo JSON (serialización)
    # ---------------------------------------------------
    def guardar_datos(self):
        data = {pid: prod.to_dict() for pid, prod in self.productos.items()}
        with open(self.archivo, "w") as f:
            json.dump(data, f, indent=4)
        print(" Datos guardados correctamente.")

    # ---------------------------------------------------
    # Cargar del archivo al iniciar (deserialización)
    # ---------------------------------------------------
    def cargar_datos(self):
        if not os.path.exists(self.archivo):
            return  # Si no existe, no hace nada

        with open(self.archivo, "r") as f:
            data = json.load(f)

        for pid, prod in data.items():
            self.productos[pid] = Producto(
                prod["id"], prod["nombre"], prod["cantidad"], prod["precio"]
            )
        print(" Datos cargados correctamente.")
# -------------------------------------------------------
# Menú interactivo del sistema
# -------------------------------------------------------
def menu():
    inventario = Inventario()

    while True:
        print("\n===== SISTEMA DE GESTIÓN DE INVENTARIOS =====")
        print("1. Añadir producto")
        print("2. Eliminar producto")
        print("3. Buscar por nombre")
        print("4. Actualizar producto")
        print("5. Mostrar inventario")
        print("6. Guardar datos")
        print("7. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            id_p = input("ID producto: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            p = Producto(id_p, nombre, cantidad, precio)
            inventario.agregar_producto(p)

        elif opcion == "2":
            id_p = input("ID a eliminar: ")
            inventario.eliminar_producto(id_p)

        elif opcion == "3":
            nombre = input("Nombre a buscar: ")
            resultados = inventario.buscar_por_nombre(nombre)
            if resultados:
                for p in resultados:
                    print(f"ID: {p.get_id()} | {p.get_nombre()} | Cant: {p.get_cantidad()} | Precio: {p.get_precio()}")
            else:
                print("❌ No se encontraron coincidencias.")

        elif opcion == "4":
            id_p = input("ID del producto: ")
            nueva_cantidad = input("Nueva cantidad (ENTER para omitir): ")
            nuevo_precio = input("Nuevo precio (ENTER para omitir): ")

            inventario.actualizar_producto(
                id_p,
                int(nueva_cantidad) if nueva_cantidad else None,
                float(nuevo_precio) if nuevo_precio else None
            )

        elif opcion == "5":
            inventario.mostrar_inventario()

        elif opcion == "6":
            inventario.guardar_datos()

        elif opcion == "7":
            inventario.guardar_datos()
            print(" Saliendo del sistema...")
            break

        else:
            print("❌ Opción incorrecta. Intente de nuevo.")
if __name__ == "__main__":
    menu()
            