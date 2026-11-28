
from clientes import Cliente
from excepciones import ErrorCliente, ErrorServicio, ErrorReserva
from reservas import Reserva


class SistemaIntegral:

    def __init__(self):
        self.clientes = []
        self.servicios = []
        self.reservas = []

    def registrar_cliente(self, nombre, apellido, documento, correo, telefono):
        try:
            cliente = Cliente(nombre, apellido, documento, correo, telefono)

            for existente in self.clientes:
                if existente._documento == cliente._documento:
                    raise ErrorCliente("El cliente ya está registrado.")

        except ErrorCliente:
            raise

        else:
            self.clientes.append(cliente)
            print("Cliente registrado correctamente.")
            return cliente

    def agregar_servicio(self, servicio):
        try:
            if servicio is None:
                raise ErrorServicio("El servicio no puede estar vacío.")

            if not hasattr(servicio, "calcular_costo"):
                raise ErrorServicio("El servicio no es válido.")

        except ErrorServicio:
            raise

        else:
            self.servicios.append(servicio)
            print("Servicio agregado correctamente.")

    def crear_reserva(self, cliente, servicio, duracion):
        try:
            if cliente not in self.clientes:
                raise ErrorReserva("El cliente no está registrado.")

            if servicio not in self.servicios:
                raise ErrorReserva("El servicio no está registrado.")

            reserva = Reserva(cliente, servicio, duracion)

        except ErrorReserva:
            raise

        else:
            self.reservas.append(reserva)
            print("Reserva creada correctamente.")
            return reserva

    def mostrar_clientes(self):
        for cliente in self.clientes:
            print(cliente.obtener_informacion())

    def mostrar_servicios(self):
        for servicio in self.servicios:
            print(servicio.describir_servicio())

    def mostrar_reservas(self):
        for reserva in self.reservas:
            print(
                f"Cliente: {reserva.cliente._nombre} | "
                f"Servicio: {reserva.servicio.describir_servicio()} | "
                f"Estado: {reserva.estado}"
            )
