# products.py  (Lab 11)
# SRP: representar un producto de la tienda y validar su propio retiro de stock.
from exceptions import CantidadInvalida, StockInsuficiente


class Producto:
    def __init__(self, codigo, nombre, stock, precio_gemas, solo_pro=False):
        self.codigo = codigo
        self.nombre = nombre
        self.stock = stock
        self.precio_gemas = precio_gemas
        self.solo_pro = solo_pro  # True = solo perfiles Pro pueden canjearlo

    def validar(self, cantidad):
        """Lanza la excepción correspondiente si la cantidad no se puede retirar."""
        # Entero positivo (bool también es int en Python, se descarta). 'raise' lanza el error.
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise CantidadInvalida(
                f"La cantidad debe ser un entero positivo (recibido: {cantidad!r}).")
        if cantidad > self.stock:
            raise StockInsuficiente(
                f"Stock insuficiente de '{self.nombre}': disponible {self.stock}, "
                f"solicitado {cantidad}.")

    def retirar(self, cantidad):
        """Descuenta del stock y devuelve el stock restante."""
        self.validar(cantidad)       # si falla, el stock no se modifica
        self.stock -= cantidad
        return self.stock
