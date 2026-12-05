
import pytest
from inventario import Inventario


@pytest.fixture
def inventario():
    return Inventario()


def test_registrar_producto(inventario):
    assert inventario.registrar_producto("Laptop", 800, 5) == True


def test_registrar_producto_nombre_vacio(inventario):
    with pytest.raises(ValueError):
        inventario.registrar_producto("", 800, 5)


def test_registrar_producto_precio_negativo(inventario):
    with pytest.raises(ValueError):
        inventario.registrar_producto("Laptop", -800, 5)


def test_registrar_producto_cantidad_negativa(inventario):
    with pytest.raises(ValueError):
        inventario.registrar_producto("Laptop", 800, -5)


def test_producto_duplicado(inventario):
    inventario.registrar_producto("Laptop", 800, 5)

    with pytest.raises(ValueError):
        inventario.registrar_producto("Laptop", 900, 3)


def test_consultar_producto(inventario):
    inventario.registrar_producto("Mouse", 15, 10)

    producto = inventario.consultar_producto("Mouse")

    assert producto["precio"] == 15
    assert producto["cantidad"] == 10


def test_actualizar_stock(inventario):
    inventario.registrar_producto("Teclado", 25, 5)

    assert inventario.actualizar_stock("Teclado", 20) == True
    assert inventario.consultar_producto("Teclado")["cantidad"] == 20


def test_eliminar_producto(inventario):
    inventario.registrar_producto("Monitor", 150, 3)

    assert inventario.eliminar_producto("Monitor") == True

    with pytest.raises(ValueError):
        inventario.consultar_producto("Monitor")


def test_calcular_valor_total(inventario):
    inventario.registrar_producto("Laptop", 800, 2)
    inventario.registrar_producto("Mouse", 15, 4)

    assert inventario.calcular_valor_total() == 1660
