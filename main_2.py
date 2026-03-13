from models_2 import *

print("--- INICIO DE GESTIÓN DE CAFETERÍA ---\n")

print("1. Creando inventario y productos...")

mi_inventario = Inventario()
mi_inventario.agregarIngrediente("Café en grano", 100)
mi_inventario.agregarIngrediente("Leche de Almendra", 5) 
mi_inventario.agregarIngrediente("Azúcar", 50)


cafe = Bebida(101, "Latte Macchiato", 55.0, "Grande", "CALIENTE")
frappe = Bebida(102, "Frappé Mocha", 70.0, "Mediano", "FRIA")
pastel_zanahoria = Postre(201, "Pastel de Zanahoria", 65.0, esVegano=True, sinGluten=False)
brownie = Postre(202, "Brownie Clásico", 45.0, esVegano=False, sinGluten=False)
print("   -> Productos e inventario listos.\n")



print("2. Creando clientes y empleados...")
cliente1 = Cliente(1, "María Gómez", "maria@mail.com", puntosFidelidad=120)
empleado1 = Empleado(99, "Jorge Ruiz", "jorge@cafe.com", "EMP01", "BARISTA")
print("   -> Personas listas.\n")



print("3. Preparando el pedido de prueba...")

print(cafe.agregarExtra("Leche de Almendra"))
print(cafe.agregarExtra("Shot de Vainilla"))


pedido1 = Pedido(5001, [cafe, brownie])

cliente1.historialPedidos.append(pedido1)
print("   -> Pedido listo.\n")

print("\n--- EJECUCIÓN DE MÉTODOS Y RESULTADOS ---\n")

print("--- Pruebas Módulo de Personas ---")
print(cliente1.login())
print(cliente1.actualizarPerfil())
print(cliente1.realizarPedido())
print(cliente1.consultarHistorial())
print(cliente1.canjearPuntos())

print(empleado1.login())
print(empleado1.actualizarInventario())
print(empleado1.cambiarEstadoPedido("PREPARANDO"))
print("-" * 35)

print("\n--- Pruebas Módulo de Productos ---")
print(f"La bebida '{cafe.nombre}' tiene los modificadores: {cafe.modificadores}")
print(f"Precio final de '{cafe.nombre}' (con extras): ${cafe.calcularPrecioFinal():.2f}")
print(f"El postre '{pastel_zanahoria.nombre}' es vegano: {pastel_zanahoria.esVegano}")
print("-" * 35)

print("\n--- Pruebas Logística y Ventas ---")
print(pedido1.validarStock(mi_inventario))
print(pedido1.calcularTotal())
print(f"Estado actual del pedido {pedido1.idPedido}: {pedido1.estado}")

print("\nPruebas de Inventario:")
print(mi_inventario.reducirStock("Café en grano", 2))
print(mi_inventario.notificarFaltante()) 
print("-" * 35)

print("\n--- VALIDACIÓN DE DATOS FINALIZADA ---")