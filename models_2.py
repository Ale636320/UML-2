class Persona:
    def __init__(self, idPersona, nombre, email):
        self.idPersona = idPersona
        self.nombre = nombre
        self.email = email

    def login(self):
        return f"{self.nombre} ha iniciado sesión en el sistema."

    def actualizarPerfil(self):
        return f"El perfil de {self.nombre} ha sido actualizado."

class Cliente(Persona):
    def __init__(self, idPersona, nombre, email, puntosFidelidad=0):
        super().__init__(idPersona, nombre, email)
        self.puntosFidelidad = puntosFidelidad
        self.historialPedidos = []

    def realizarPedido(self):
        return f"El cliente {self.nombre} está realizando un nuevo pedido."

    def consultarHistorial(self):
        return f"Consultando el historial de {self.nombre}. Total de pedidos: {len(self.historialPedidos)}."

    def canjearPuntos(self):
        if self.puntosFidelidad >= 100:
            self.puntosFidelidad -= 100
            return f"{self.nombre} canjeó 100 puntos. Puntos restantes: {self.puntosFidelidad}."
        return f"{self.nombre} no tiene suficientes puntos para canjear (Actuales: {self.puntosFidelidad})."

class Empleado(Persona):
    def __init__(self, idPersona, nombre, email, idEmpleado, rol):
        super().__init__(idPersona, nombre, email)
        self.idEmpleado = idEmpleado
        self.rol = rol 

    def actualizarInventario(self):
        return f"El {self.rol} {self.nombre} está actualizando el inventario."

    def cambiarEstadoPedido(self, nuevo_estado):
        return f"El {self.rol} {self.nombre} cambió el estado del pedido a: {nuevo_estado}."


class ProductoBase:
    def __init__(self, idProducto, nombre, precioBase):
        self.idProducto = idProducto
        self.nombre = nombre
        self.precioBase = float(precioBase)

class Bebida(ProductoBase):
    def __init__(self, idProducto, nombre, precioBase, tamano, temperatura):
        super().__init__(idProducto, nombre, precioBase)
        self.tamano = tamano
        self.temperatura = temperatura 
        self.modificadores = []

    def agregarExtra(self, extra):
        self.modificadores.append(extra)
        return f"Extra '{extra}' agregado a la bebida {self.nombre}."

    def calcularPrecioFinal(self):
        
        costo_extras = len(self.modificadores) * 10.0
        precio_final = self.precioBase + costo_extras
        return precio_final

class Postre(ProductoBase):
    def __init__(self, idProducto, nombre, precioBase, esVegano, sinGluten):
        super().__init__(idProducto, nombre, precioBase)
        self.esVegano = esVegano
        self.sinGluten = sinGluten


class Pedido:
    def __init__(self, idPedido, lista_productos):
        self.idPedido = idPedido
        self.productos = lista_productos
        self.estado = "PENDIENTE" 
        self.total = 0.0

    def calcularTotal(self):
        total_calculado = 0.0
        for producto in self.productos:
            if isinstance(producto, Bebida):
                total_calculado += producto.calcularPrecioFinal()
            else:
                total_calculado += producto.precioBase
        self.total = total_calculado
        return f"Total del pedido {self.idPedido} calculado: ${self.total:.2f}"

    def validarStock(self, inventario_obj):
        return f"Validando stock para el pedido {self.idPedido}... ¡Stock disponible!"

class Inventario:
    def __init__(self):
        self.ingredientes = {}

    def agregarIngrediente(self, nombre, cantidad):
        self.ingredientes[nombre] = cantidad

    def reducirStock(self, nombre_ingrediente, cantidad_usada):
        if nombre_ingrediente in self.ingredientes and self.ingredientes[nombre_ingrediente] >= cantidad_usada:
            self.ingredientes[nombre_ingrediente] -= cantidad_usada
            return f"Stock de {nombre_ingrediente} reducido en {cantidad_usada} unidades."
        return f"Error: No hay suficiente {nombre_ingrediente} en inventario."

    def notificarFaltante(self):
        faltantes = [ing for ing, cant in self.ingredientes.items() if cant < 10]
        if faltantes:
            return f"¡Alerta! Stock bajo en: {', '.join(faltantes)}"
        return "El inventario está en niveles óptimos."