
class Inventario:
    def __init__(self):
        self.productos = {}

    def registrar_producto(self, nombre, precio, cantidad):
        if not nombre:
            raise ValueError("El nombre es obligatorio")

        if precio < 0:
            raise ValueError("El precio no puede ser negativo")

        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")

        if nombre in self.productos:
            raise ValueError("El producto ya existe")

        self.productos[nombre] = {
            "precio": precio,
            "cantidad": cantidad
        }

        return True

    def consultar_producto(self, nombre):
        if nombre not in self.productos:
            raise ValueError("Producto no encontrado")

        return self.productos[nombre]

    def actualizar_stock(self, nombre, cantidad):
        if nombre not in self.productos:
            raise ValueError("Producto no encontrado")

        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")

        self.productos[nombre]["cantidad"] = cantidad
        return True

    def eliminar_producto(self, nombre):
        if nombre not in self.productos:
            raise ValueError("Producto no encontrado")

        del self.productos[nombre]
        return True

    def calcular_valor_total(self):
        return sum(
            producto["precio"] * producto["cantidad"]
            for producto in self.productos.values()
        )
