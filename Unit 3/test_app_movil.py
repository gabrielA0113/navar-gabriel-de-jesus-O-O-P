#Lab 10 Unit test
#Research and add below (comments)
#What the pytest library is used for
#and what is required to use it.

# pytest es un framework de Python para escribir y ejecutar pruebas automatizadas
# (unitarias, de integración, funcionales). Sirve para verificar que cada parte del
# código (funciones, clases, excepciones) se comporta como se espera, detectar errores
# al cambiar el código y dar reportes claros con "pytest -v".
# Requisitos: Python 3.8 o superior, instalar pytest (pip install pytest), nombrar los
# archivos test_*.py (o *_test.py), las funciones test_*, y usar assert para validar.
# Se ejecuta desde la consola con: pytest -v

import pytest
from app_movil import (PerfilMovil, PerfilPro,
                       SuscripcionExpiradaError, PuntosInsuficientesError)


@pytest.fixture
def perfil():
    return PerfilMovil("rodolfo")


@pytest.fixture
def perfil_pro():
    return PerfilPro("rodolfo_pro", meses_suscripcion=3)


# --- Integridad estructural y aserciones ---
def test_valores_iniciales(perfil):
    assert perfil.username == "rodolfo"
    assert perfil.gemas == 50
    assert perfil.racha_dias == 1
    assert perfil.notificaciones_activas is True


def test_ganar_y_gastar_consistencia(perfil):
    assert perfil.ganar_gemas(30) == 80
    assert perfil.gastar_gemas(20) == 60
    assert perfil.gemas == 60


# --- Excepciones (pytest.raises) ---
def test_gastar_mas_de_lo_disponible(perfil):
    with pytest.raises(PuntosInsuficientesError):
        perfil.gastar_gemas(51)


@pytest.mark.parametrize("cantidad", [0, -1, -100])
def test_gastar_cantidad_invalida(perfil, cantidad):
    with pytest.raises(ValueError):
        perfil.gastar_gemas(cantidad)


def test_gemas_iniciales_negativas():
    with pytest.raises(ValueError):
        PerfilMovil("x", gemas=-5)


def test_meses_iniciales_invalidos():
    with pytest.raises(ValueError):
        PerfilPro("x", meses_suscripcion=0)


# --- Parametrizadas ---
@pytest.mark.parametrize("cantidad, esperado", [(1, 51), (10, 60), (50, 100), (1000, 1050)])
def test_ganar_gemas_validas(perfil, cantidad, esperado):
    assert perfil.ganar_gemas(cantidad) == esperado


@pytest.mark.parametrize("cantidad", [0, -1, -50])
def test_ganar_gemas_invalidas(perfil, cantidad):
    with pytest.raises(ValueError):
        perfil.ganar_gemas(cantidad)


# --- Tipo y jerarquía (isinstance) ---
def test_herencia(perfil_pro):
    assert isinstance(perfil_pro, PerfilPro)
    assert isinstance(perfil_pro, PerfilMovil)
    assert issubclass(PerfilPro, PerfilMovil)


def test_pro_descarga_exitosa(perfil_pro):
    assert perfil_pro.es_pro is True
    assert perfil_pro.descargar_contenido_offline() == "descarga offline completada"


def test_pro_suscripcion_expirada(perfil_pro):
    perfil_pro.meses_suscripcion = 0
    with pytest.raises(SuscripcionExpiradaError):
        perfil_pro.descargar_contenido_offline()
    assert perfil_pro.es_pro is False
