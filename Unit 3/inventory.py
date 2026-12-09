# inventory.py  (Lab 11)
# SRP: administrar la colección de productos y coordinar el canje con el perfil.
from exceptions import ProductoNoEncontrado, SuscripcionExpiradaError
from products import Producto


class Inventario:
    def __init__(self):
        self.productos = {
            "S001": Producto("S001", "Skin de avatar", 10, 20),
            "B002": Producto("B002", "Boost x2 (1 hora)", 5, 15),
            "M003": Producto("M003", "Marco dorado", 3, 30),
            "P004": Producto("P004", "Tema oscuro Pro", 20, 25, solo_pro=True),
        }

    def listar(self):
        return list(self.productos.values())

    def retirar(self, codigo, cantidad):
        """Retiro simple de stock (Lab 11)."""
        if codigo not in self.productos:
            raise ProductoNoEncontrado(f"El producto con código '{codigo}' no existe.")
        # Las excepciones de Producto se propagan hacia main.py (sin try/except aquí).
        return self.productos[codigo].retirar(cantidad)

    def canjear(self, perfil, codigo, cantidad):
        """Canje: el perfil paga con gemas y se descuenta el stock. Devuelve el stock restante.
        Se valida TODO antes de modificar algo, así un error nunca deja datos a medias."""
        if codigo not in self.productos:
            raise ProductoNoEncontrado(f"El producto con código '{codigo}' no existe.")
        producto = self.productos[codigo]
        if producto.solo_pro and not getattr(perfil, "es_pro", False):
            raise SuscripcionExpiradaError(
                f"'{producto.nombre}' es exclusivo de perfiles Pro con suscripción activa.")
        producto.validar(cantidad)                                 # CantidadInvalida / StockInsuficiente
        perfil.gastar_gemas(producto.precio_gemas * cantidad)      # PuntosInsuficientesError
        return producto.retirar(cantidad)
