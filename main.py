
import os
import logging

from sistema_integral import SistemaIntegral
from nuestro_servicios import ReservaSala, AlquilerEquipo, Asesoria
from excepciones import ErrorCliente, ErrorServicio, ErrorReserva


os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/software_fj.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def ejecutar_pruebas():

    sistema = SistemaIntegral()

    print("\n===================================")
    print(" SISTEMA INTEGRAL SOFTWARE FJ")
    print("===================================\n")

    # Registrar un cliente
    try:
        cliente = sistema.registrar_cliente(
            "Rocio", "Penagos", "52347591",
            "roci1068@gmail.com", "3195446544"
        )
        print("Cliente registrado correctamente.")
        logging.info("Cliente registrado correctamente.")

    except ErrorCliente as error:
        print("Error al registrar cliente:", error)
        logging.exception("Error al registrar cliente.")

    # Probar el registro con un dato incorrecto
    try:
        sistema.registrar_cliente(
            "", "Torres", "567430",
            "correo@gmail.com", "319476843"
        )

    except ErrorCliente as error:
        print("Error controlado:", error)
        logging.exception("Intento de registro inválido.")

    # Agregar los servicios
    sala = ReservaSala("Sala de reuniones", 70000)
    sistema.agregar_servicio(sala)

    equipo = AlquilerEquipo("Computador portátil", 50000)
    sistema.agregar_servicio(equipo)

    asesoria = Asesoria("Asesoría empresarial", 45000)
    sistema.agregar_servicio(asesoria)

    # Probar qué pasa cuando el servicio está vacío
    try:
        sistema.agregar_servicio(None)

    except ErrorServicio as error:
        print("Error controlado:", error)
        logging.exception("Intento de agregar servicio inválido.")

    # Crear una reserva
    try:
        reserva = sistema.crear_reserva(cliente, sala, 2)

    except ErrorReserva as error:
        print("Error al crear reserva:", error)
        logging.exception("Error al crear reserva.")

    else:
        print("Reserva creada correctamente.")
        logging.info("Reserva creada correctamente.")

    # Probar una reserva con duración incorrecta
    try:
        sistema.crear_reserva(cliente, equipo, -2)

    except ErrorReserva as error:
        print("Error controlado:", error)
        logging.exception("Intento de reserva con duración inválida.")

    # Confirmar y procesar la reserva
    try:
        total = reserva.confirmar()
        print("\nTotal de la reserva: $", total)
        print(reserva.procesar())
        logging.info("Reserva confirmada y procesada.")

    except ErrorReserva as error:
        print("Error al procesar reserva:", error)
        logging.exception("Error al procesar reserva.")

    # Cancelar la reserva
    try:
        print(reserva.cancelar())
        logging.info("Reserva cancelada.")

    except ErrorReserva as error:
        print("Error al cancelar reserva:", error)
        logging.exception("Error al cancelar reserva.")

    # Mostrar los datos registrados
    print("\n========== CLIENTES ==========")
    sistema.mostrar_clientes()

    print("\n========== SERVICIOS ==========")
    sistema.mostrar_servicios()

    print("\n========== RESERVAS ==========")
    sistema.mostrar_reservas()

    print("\nSistema finalizado.")
    logging.info("Finalización de las pruebas.")


if __name__ == "__main__":
    try:
        ejecutar_pruebas()

    except Exception as error:
        logging.exception("Error inesperado en la aplicación.")
        print("Se presentó un error inesperado:", error)

    finally:
        print("\nEjecución finalizada.")

