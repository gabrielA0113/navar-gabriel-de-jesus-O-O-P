import pytest
from app_movil import PerfilMovil, PerfilPro
from exceptions import (ErrorInventario, ProductoNoEncontrado, CantidadInvalida,
                        StockInsuficiente, PuntosInsuficientesError, SuscripcionExpiradaError)
from inventory import Inventario


@pytest.fixture
def inv():
    return Inventario()


@pytest.fixture
def perfil():
    return PerfilMovil("rodolfo")


def test_canje_exitoso(inv, perfil):
    assert inv.canjear(perfil, "S001", 2) == 8
    assert perfil.gemas == 10


@pytest.mark.parametrize("codigo, cantidad, exc", [
    ("Z999", 1, ProductoNoEncontrado),
    ("S001", 0, CantidadInvalida),
    ("S001", -3, CantidadInvalida),
    ("S001", "x", CantidadInvalida),
    ("M003", 10, StockInsuficiente),
    ("S001", 3, PuntosInsuficientesError),   # 60 gemas > 50
    ("P004", 1, SuscripcionExpiradaError),   # exclusivo Pro
])
def test_errores_no_modifican_stock_ni_gemas(inv, perfil, codigo, cantidad, exc):
    stock_antes = [p.stock for p in inv.listar()]
    with pytest.raises(exc):
        inv.canjear(perfil, codigo, cantidad)
    assert [p.stock for p in inv.listar()] == stock_antes
    assert perfil.gemas == 50


def test_perfil_pro_canjea_producto_pro(inv):
    pro = PerfilPro("pro", meses_suscripcion=3)
    assert inv.canjear(pro, "P004", 1) == 19
    assert pro.gemas == 25


def test_jerarquia_excepciones():
    for exc in (ProductoNoEncontrado, CantidadInvalida, StockInsuficiente,
                PuntosInsuficientesError, SuscripcionExpiradaError):
        assert issubclass(exc, ErrorInventario)
