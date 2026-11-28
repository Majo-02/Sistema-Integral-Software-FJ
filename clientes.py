
from excepciones import ErrorCliente


class Cliente:

    def __init__(self, nombre, apellido, documento, correo, telefono):
        self._nombre = nombre
        self._apellido = apellido
        self._documento = documento
        self._correo = correo
        self._telefono = telefono

        self.validar_datos()

    def validar_datos(self):

        if not isinstance(self._nombre, str) or not self._nombre.strip():
            raise ErrorCliente("El nombre es obligatorio.")

        if not isinstance(self._apellido, str) or not self._apellido.strip():
            raise ErrorCliente("El apellido es obligatorio.")

        if not isinstance(self._documento, str) or not self._documento.strip():
            raise ErrorCliente("El documento es obligatorio.")

        if not isinstance(self._correo, str) or "@" not in self._correo or "." not in self._correo.split("@")[-1]:
            raise ErrorCliente("El correo no tiene un formato válido.")

        if not isinstance(self._telefono, str) or not self._telefono.isdigit():
            raise ErrorCliente("El teléfono debe contener solamente números.")

        if len(self._telefono) < 7 or len(self._telefono) > 15:
            raise ErrorCliente("La longitud del teléfono no es válida.")

    def obtener_informacion(self):
        return (
            f"Nombre: {self._nombre}\n"
            f"Apellido: {self._apellido}\n"
            f"Documento: {self._documento}\n"
            f"Correo: {self._correo}\n"
            f"Teléfono: {self._telefono}\n"
        )
