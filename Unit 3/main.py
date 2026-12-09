# main.py
# SRP: interacción con el usuario y manejo de errores.
from app_movil import PerfilMovil, PerfilPro
from exceptions import ErrorInventario
from inventory import Inventario


def main():
    inventario = Inventario()

    es_pro = input("¿Perfil Pro? (s/n): ").strip().lower() == "s"
    perfil = PerfilPro("rodolfo", meses_suscripcion=3) if es_pro else PerfilMovil("rodolfo")

    print(f"\nUsuario: {perfil.username} | Gemas: {perfil.gemas} | {'Pro' if es_pro else 'Normal'}")
    print("=== TIENDA ===")
    for p in inventario.listar():
        extra = " [solo Pro]" if p.solo_pro else ""
        print(f"{p.codigo} - {p.nombre}: {p.stock} en stock, {p.precio_gemas} gemas{extra}")

    codigo = input("\nCódigo del producto: ").strip().upper()

    try:
        # int() lanza ValueError si el usuario escribe texto en lugar de un número.
        cantidad = int(input("Cantidad a canjear: "))
        restante = inventario.canjear(perfil, codigo, cantidad)
    except ValueError:
        print("Error: la cantidad debe ser un número entero.")
    except ErrorInventario as e:
        # Atrapa ProductoNoEncontrado, CantidadInvalida, StockInsuficiente,
        # PuntosInsuficientesError y SuscripcionExpiradaError (todas heredan de ErrorInventario).
        print(f"Error ({type(e).__name__}): {e}")
    else:
        # Solo se ejecuta si NO hubo excepciones.
        print(f"Canje exitoso. Stock restante de {codigo}: {restante} | "
              f"Gemas restantes: {perfil.gemas}")


if __name__ == "__main__":
    main()
