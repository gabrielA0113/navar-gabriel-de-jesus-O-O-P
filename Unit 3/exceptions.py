# exceptions.py
# SRP: definir TODAS las excepciones personalizadas del proyecto (Lab 10 + Lab 11).

class ErrorInventario(Exception):
    """Base de los errores de la tienda/inventario. main.py puede atrapar
    cualquiera de las excepciones de abajo con un solo 'except ErrorInventario'."""
    pass


# --- Lab 11: errores del inventario ---
class ProductoNoEncontrado(ErrorInventario):
    """El código del producto no existe en el inventario."""
    pass


class CantidadInvalida(ErrorInventario):
    """La cantidad es cero, negativa o no es un entero."""
    pass


class StockInsuficiente(ErrorInventario):
    """Se pide más cantidad de la que hay en existencia."""
    pass


# --- Lab 10: errores del perfil móvil (ahora también heredan de ErrorInventario) ---
class SuscripcionExpiradaError(ErrorInventario):
    """Operación restringida sin membresía Pro activa."""
    pass


class PuntosInsuficientesError(ErrorInventario):
    """La transacción excede el saldo de gemas disponible."""
    pass
