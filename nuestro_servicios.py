
from abc import ABC, abstractmethod
from excepciones import ErrorServicio


class Servicio(ABC):

    def __init__(self, nombre, precio):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ErrorServicio("El nombre del servicio es obligatorio.")

        if isinstance(precio, bool) or not isinstance(precio, (int, float)) or precio <= 0:
            raise ErrorServicio("El precio debe ser un número mayor que cero.")

        self.nombre = nombre
        self.precio = precio

    @abstractmethod
    def validar_parametros(self, duracion):
        pass

    @abstractmethod
    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        pass

    @abstractmethod
    def describir_servicio(self):
        pass

    def calcular_total(self, duracion, impuesto=0, descuento=0):
        self.validar_parametros(duracion)

        if not 0 <= impuesto <= 1:
            raise ErrorServicio("El impuesto debe estar entre 0 y 1.")

        if not 0 <= descuento <= 1:
            raise ErrorServicio("El descuento debe estar entre 0 y 1.")

        subtotal = self.precio * duracion
        total = subtotal + (subtotal * impuesto)
        total -= subtotal * descuento

        return round(total, 2)


class ReservaSala(Servicio):

    def validar_parametros(self, duracion):
        if isinstance(duracion, bool) or not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ErrorServicio("La duración de la sala debe ser mayor que cero.")

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        return self.calcular_total(duracion, impuesto, descuento)

    def describir_servicio(self):
        return "Reserva de salas para reuniones."


class AlquilerEquipo(Servicio):

    def validar_parametros(self, duracion):
        if isinstance(duracion, bool) or not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ErrorServicio("La duración del alquiler debe ser mayor que cero.")

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        return self.calcular_total(duracion, impuesto, descuento)

    def describir_servicio(self):
        return "Alquiler de equipos tecnológicos."


class Asesoria(Servicio):

    def validar_parametros(self, duracion):
        if isinstance(duracion, bool) or not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ErrorServicio("La duración de la asesoría debe ser mayor que cero.")

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        return self.calcular_total(duracion, impuesto, descuento)

    def describir_servicio(self):
        return "Asesorías especializadas para empresas."

