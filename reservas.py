
from excepciones import ErrorReserva


class Reserva:
    def __init__(self, cliente, servicio, duracion):
        if cliente is None:
            raise ErrorReserva("Debe seleccionar un cliente.")

        if servicio is None:
            raise ErrorReserva("Debe seleccionar un servicio.")

        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
            raise ErrorReserva("La duración debe ser mayor que cero.")

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"
        self.total = 0

    def confirmar(self):
        if self.estado != "Pendiente":
            raise ErrorReserva("La reserva no se puede confirmar.")

        self.total = self.servicio.calcular_costo(self.duracion)
        self.estado = "Confirmada"
        return self.total

    def cancelar(self):
        if self.estado == "Cancelada":
            raise ErrorReserva("La reserva ya está cancelada.")

        self.estado = "Cancelada"
        return "La reserva fue cancelada correctamente."

    def procesar(self):
        try:
            if self.estado != "Confirmada":
                raise ErrorReserva("Primero debe confirmar la reserva.")

            return (
                f"Reserva procesada correctamente. "
                f"Cliente: {self.cliente._nombre}. "
                f"Servicio: {self.servicio.nombre}. "
                f"Total: ${self.total}"
            )

        except ErrorReserva:
            raise

        except Exception as error:
            raise ErrorReserva(
                "No fue posible procesar la reserva."
            ) from error

