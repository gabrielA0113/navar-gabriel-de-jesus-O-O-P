# app_movil.py  (Lab 10)
# SRP: modelar los perfiles de usuario y sus gemas. Las excepciones viven en exceptions.py.
from exceptions import SuscripcionExpiradaError, PuntosInsuficientesError  # noqa: F401


class PerfilMovil:
    def __init__(self, username: str, gemas: int = 50, racha_dias: int = 1,
                 notificaciones_activas: bool = True):
        if gemas < 0:
            raise ValueError("las gemas no pueden ser negativas")
        self.username = username
        self.gemas = gemas
        self.racha_dias = racha_dias
        self.notificaciones_activas = notificaciones_activas

    def ganar_gemas(self, cantidad: int) -> int:
        if cantidad <= 0:
            raise ValueError("la cantidad debe ser mayor que 0")
        self.gemas += cantidad
        return self.gemas

    def gastar_gemas(self, cantidad: int) -> int:
        if cantidad <= 0:
            raise ValueError("la cantidad debe ser mayor que 0")
        if cantidad > self.gemas:
            raise PuntosInsuficientesError(
                f"gemas insuficientes: tienes {self.gemas}, necesitas {cantidad}")
        self.gemas -= cantidad
        return self.gemas


class PerfilPro(PerfilMovil):
    def __init__(self, username, gemas: int = 50, meses_suscripcion: int = 1):
        super().__init__(username, gemas)
        if meses_suscripcion <= 0:
            raise ValueError("el periodo inicial debe ser mayor que 0")
        self.meses_suscripcion = meses_suscripcion
        self.es_pro = True

    def descargar_contenido_offline(self) -> str:
        if self.meses_suscripcion == 0:
            self.es_pro = False
            raise SuscripcionExpiradaError("la suscripción expiró")
        return "descarga offline completada"
