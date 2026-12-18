import pandas as pd
from datetime import date
from abc import ABC, abstractmethod
FILE_PATH = "PR01 Datos.xlsx"
def cargar_datos():
    with pd.ExcelFile(FILE_PATH,engine="openpyxl") as fichero:
        datos = {}
        for nombre_hoja in fichero.sheet_names:
            df = pd.read_excel(fichero, sheet_name=nombre_hoja)
            df = df.fillna("")
            datos[nombre_hoja] = df.to_dict(orient="records")
    return datos

class Persona(ABC):
    def __init__(
        self,
        id_persona: str,
        nombre: str,
        apellidos: str,
        telefono: int,
        email_corporativo: str,
        email_personal: str,
        fecha_ingreso: date,
        fecha_salida: date,
    ):
        self.__id_persona = id_persona
        self.__nombre = nombre
        self.__apellidos = apellidos
        self.__telefono = telefono
        self.__email_corporativo = email_corporativo
        self.__email_personal = email_personal
        self.__fecha_ingreso = fecha_ingreso
        self.__fecha_salida = fecha_salida

    @property
    def id_persona(self) -> str:
        return self.__id_persona

    @id_persona.setter
    def id_persona(self, id_persona: str) -> None:
        self.__id_persona = id_persona

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre: str) -> None:
        self.__nombre = nombre

    @property
    def apellidos(self) -> str:
        return self.__apellidos

    @apellidos.setter
    def apellidos(self, apellidos: str) -> None:
        self.__apellidos = apellidos

    @property
    def telefono(self) -> int:
        return self.__telefono

    @telefono.setter
    def telefono(self, telefono: int) -> None:
        self.__telefono = telefono

    @property
    def email_corporativo(self) -> str:
        return self.__email_corporativo

    @email_corporativo.setter
    def email_corporativo(self, email_corporativo: str) -> None:
        self.__email_corporativo = email_corporativo

    @property
    def email_personal(self) -> str:
        return self.__email_personal

    @email_personal.setter
    def email_personal(self, email_personal: str) -> None:
        self.__email_personal = email_personal

    @property
    def fecha_ingreso(self) -> date:
        return self.__fecha_ingreso

    @fecha_ingreso.setter
    def fecha_ingreso(self, fecha_ingreso: date) -> None:
        self.__fecha_ingreso = fecha_ingreso

    @property
    def fecha_salida(self) -> date:
        return self.__fecha_salida

    @fecha_salida.setter
    def fecha_salida(self, fecha_salida: date) -> None:
        self.__fecha_salida = fecha_salida

    def nombre_completo(self) -> str:
        return f"{self.nombre} {self.apellidos}"

    def es_activo(self) -> bool:
        return self.fecha_salida == ""

    def dar_de_baja(self):
        self.fecha_salida = date.today()
    @abstractmethod
    def to_dict(self):
        pass

class Alumno(Persona):
    def __init__(
        self,
        id_persona: str,
        nombre: str,
        apellidos: str,
        telefono: int,
        email_corporativo: str,
        email_personal: str,
        fecha_ingreso: date,
        fecha_salida: date | None,
        grupo_actual: str,
        curso_academico: str,
    ):
        super().__init__(
            id_persona,
            nombre,
            apellidos,
            telefono,
            email_corporativo,
            email_personal,
            fecha_ingreso,
            fecha_salida,
        )
        self.__grupo_actual = grupo_actual
        self.__curso_academico = curso_academico

    @property
    def grupo_actual(self) -> str:
        return self.__grupo_actual

    @grupo_actual.setter
    def grupo_actual(self, grupo_actual: str) -> None:
        self.__grupo_actual = grupo_actual

    @property
    def curso_academico(self) -> str:
        return self.__curso_academico

    @curso_academico.setter
    def curso_academico(self, curso_academico: str) -> None:
        self.__curso_academico = curso_academico

    def to_dict(self) -> dict:
        return {
            "id_persona": self.id_persona,
            "nombre": self.nombre,
            "apellidos": self.apellidos,
            "telefono": self.telefono,
            "email_corporativo": self.email_corporativo,
            "email_personal": self.email_personal,
            "fecha_ingreso": self.fecha_ingreso.isoformat() if self.fecha_ingreso else None,
            "fecha_salida": self.fecha_salida.isoformat() if self.fecha_salida else None,
            "grupo_actual": self.grupo_actual,
            "curso_academico": self.curso_academico,
        }