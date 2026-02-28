import json
import os


class Producto:
    """
    Clase que representa un producto dentro del inventario.
    Cada producto tiene un ID único, nombre, cantidad disponible y precio.
    """

    def __init__(self, id_producto: str, nombre: str, cantidad: int, precio: float):
        """
        Constructor de la clase Producto.
        Inicializa los atributos del producto.
        """
        self._id = id_producto
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # ==============================
    # MÉTODOS GET (OBTENER VALORES)
    # ==============================

    def get_id(self) -> str:
        """Retorna el ID del producto."""
        return self._id

    def get_nombre(self) -> str:
        """Retorna el nombre del producto."""
        return self._nombre

    def get_cantidad(self) -> int:
        """Retorna la cantidad disponible del producto."""
        return self._cantidad

    def get_precio(self) -> float:
        """Retorna el precio del producto."""
        return self._precio

    # ==============================
    # MÉTODOS SET (MODIFICAR VALORES)
    # ==============================

    def set_cantidad(self, nueva_cantidad: int):
        """Actualiza la cantidad del producto."""
        self._cantidad = nueva_cantidad

    def set_precio(self, nuevo_precio: float):
        """Actualiza el precio del producto."""
        self._precio = nuevo_precio

    # ==============================
    # SERIALIZACIÓN
    # ==============================

    def to_dict(self) -> dict:
        """
        Convierte el objeto Producto en un diccionario
        para poder guardarlo en un archivo JSON.
        """
        return {
            "id": self._id,
            "nombre": self._nombre,
            "cantidad": self._cantidad,
            "precio": self._precio
        }

    @staticmethod
    def from_dict(data: dict):
        """
        Crea un objeto Producto a partir de un diccionario.
        Se utiliza cuando se cargan datos desde el archivo.
        """
        return Producto(
            data["id"],
            data["nombre"],
            data["cantidad"],
            data["precio"]
        )


class Inventario:
    """
    Clase que gestiona todos los productos.
    Utiliza un diccionario donde:
    - La clave es el ID del producto.
    - El valor es el objeto Producto.
    """

    def __init__(self):
        """Inicializa el inventario vacío."""
        self.productos = {}

    def agregar_producto(self, producto: Producto):
        """
        Agrega un nuevo producto al inventario.
        Verifica que el ID no exista previamente.
        """
        if producto.get_id() in self.productos:
            print("⚠️ El producto ya existe.")
        else:
            self.productos[producto.get_id()] = producto
            print("✅ Producto agregado correctamente.")

    def eliminar_producto(self, id_producto: str):
        """
        Elimina un producto del inventario usando su ID.
        """
        if id_producto in self.productos:
            del self.productos[id_producto]
            print("🗑 Producto eliminado.")
        else:
            print("⚠️ Producto no encontrado.")

    def actualizar_producto(self, id_producto: str, cantidad=None, precio=None):
        """
        Permite actualizar la cantidad y/o el precio de un producto.
        """
        if id_producto in self.productos:
            if cantidad is not None:
                self.productos[id_producto].set_cantidad(cantidad)
            if precio is not None:
                self.productos[id_producto].set_precio(precio)
            print("🔄 Producto actualizado.")
        else:
            print("⚠️ Producto no encontrado.")

    def buscar_por_nombre(self, nombre: str):
        """
        Busca productos cuyo nombre contenga el texto ingresado.
        La búsqueda no distingue entre mayúsculas y minúsculas.
        """
        encontrados = [
            producto for producto in self.productos.values()
            if nombre.lower() in producto.get_nombre().lower()
        ]

        if encontrados:
            for producto in encontrados:
                print(producto.to_dict())
        else:
            print("⚠️ No se encontraron productos.")

    def mostrar_todos(self):
        """
        Muestra todos los productos almacenados en el inventario.
        """
        if not self.productos:
            print("📦 El inventario está vacío.")
        else:
            for producto in self.productos.values():
                print(producto.to_dict())

    # ==============================
    # MANEJO DE ARCHIVOS
    # ==============================

    def guardar_archivo(self, nombre_archivo="inventario.json"):
        """
        Guarda el inventario en un archivo JSON.
        Se serializa el diccionario de productos.
        """
        with open(nombre_archivo, "w") as archivo:
            json.dump(
                {id: prod.to_dict() for id, prod in self.productos.items()},
                archivo,
                indent=4
            )
        print("💾 Inventario guardado correctamente.")

    def cargar_archivo(self, nombre_archivo="inventario.json"):
        """
        Carga los productos desde un archivo JSON si existe.
        """
        if os.path.exists(nombre_archivo):
            with open(nombre_archivo, "r") as archivo:
                datos = json.load(archivo)
                for id, prod_data in datos.items():
                    self.productos[id] = Producto.from_dict(prod_data)
            print("📂 Inventario cargado correctamente.")
        else:
            print("⚠️ No existe archivo previo. Se iniciará vacío.")


def menu():
    """
    Función principal que muestra el menú interactivo
    y permite al usuario gestionar el inventario.
    """
    inventario = Inventario()
    inventario.cargar_archivo()

    while True:
        print("\n===== SISTEMA DE INVENTARIO =====")
        print("1. Agregar producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto")
        print("5. Mostrar todos")
        print("6. Guardar")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            id_p = input("ID: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            inventario.agregar_producto(Producto(id_p, nombre, cantidad, precio))

        elif opcion == "2":
            inventario.eliminar_producto(input("ID: "))

        elif opcion == "3":
            id_p = input("ID: ")
            cantidad = input("Nueva cantidad (Enter para omitir): ")
            precio = input("Nuevo precio (Enter para omitir): ")
            inventario.actualizar_producto(
                id_p,
                int(cantidad) if cantidad else None,
                float(precio) if precio else None
            )

        elif opcion == "4":
            inventario.buscar_por_nombre(input("Nombre: "))

        elif opcion == "5":
            inventario.mostrar_todos()

        elif opcion == "6":
            inventario.guardar_archivo()

        elif opcion == "7":
            inventario.guardar_archivo()
            print("👋 Saliendo del sistema...")
            break

        else:
            print("⚠️ Opción inválida.")


if __name__ == "__main__":
    menu()