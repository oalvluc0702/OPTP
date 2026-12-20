import pandas as pd
from datetime import date, datetime
from abc import ABC, abstractmethod
FILE_PATH = "PR01 Datos.xlsx"

# Funcion para convertir a fecha las fechas que llegan como strings
def a_fecha(valor) -> date | None:
    if valor is None or valor == "":
        return None
    if isinstance(valor, datetime):      
        return valor.date()
    if isinstance(valor, date):
        return valor
    return date.fromisoformat(str(valor).strip())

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
        self.id_persona = id_persona
        self.nombre = nombre
        self.apellidos = apellidos
        self.telefono = telefono
        self.email_corporativo = email_corporativo
        self.email_personal = email_personal
        self.fecha_ingreso = fecha_ingreso
        self.fecha_salida = fecha_salida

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
        self.__fecha_ingreso = a_fecha(fecha_ingreso)

    @property
    def fecha_salida(self) -> date:
        return self.__fecha_salida

    @fecha_salida.setter
    def fecha_salida(self, fecha_salida: date) -> None:
        self.__fecha_salida = a_fecha(fecha_salida)

    def nombre_completo(self) -> str:
        return f"{self.nombre} {self.apellidos}"

    def es_activo(self) -> bool:
        return not self.fecha_salida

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
        self.grupo_actual = grupo_actual
        self.curso_academico = curso_academico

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

class Profesor(Persona):
    def __init__(self, id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida, curso_academico: str, asignaturas_impartidas: str):
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida)

        self.curso_academico = curso_academico
        self.asignaturas_impartidas = asignaturas_impartidas

    @property
    def curso_academico(self):
        return self.__curso_academico

    @curso_academico.setter
    def curso_academico(self, curso_academico):
        self.__curso_academico = curso_academico

    @property
    def asignaturas_impartidas(self):
        return self.__asignaturas_impartidas

    @asignaturas_impartidas.setter
    def asignaturas_impartidas(self, asignaturas_impartidas):
        self.__asignaturas_impartidas = asignaturas_impartidas

    def to_dict(self):
        return {
                    "id_persona": self.id_persona,
                    "nombre": self.nombre,
                    "apellidos": self.apellidos,
                    "telefono": self.telefono,
                    "email_corporativo": self.email_corporativo,
                    "email_personal": self.email_personal,
                    "fecha_ingreso": self.fecha_ingreso.isoformat() if self.fecha_ingreso else None,
                    "fecha_salida": self.fecha_salida.isoformat() if self.fecha_salida else None,
                    "curso_academico": self.curso_academico,
                    "asignaturas_impartidas": self.asignaturas_impartidas
                }

class PersonalCentro(Persona):
    TURNOS = {"Mañana": "Tarde",
              "Tarde": "Mañana"}
    
    def __init__(self, id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida, turno: str):
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida)

        self.turno = turno

    
    @property

    def turno(self):
        return self.__turno

    @turno.setter

    def turno(self, turno = "Mañana"):
        if turno not in self.TURNOS:
            self.__turno = "Mañana"
        else:
            self.__turno = turno
    
    def cambiar_turno(self):
        self.turno = self.TURNOS.get(self.turno)

class Conserje(PersonalCentro):
    def __init__(self, id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida, turno):
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida, turno)

    def to_dict(self):
        return {            "id_persona": self.id_persona,
                            "nombre": self.nombre,
                            "apellidos": self.apellidos,
                            "telefono": self.telefono,
                            "email_corporativo": self.email_corporativo,
                            "email_personal": self.email_personal,
                            "fecha_ingreso": self.fecha_ingreso.isoformat() if self.fecha_ingreso else None,
                            "fecha_salida": self.fecha_salida.isoformat() if self.fecha_salida else None,
                            "turno": self.turno
                        }
    
class PersonalLimpieza(PersonalCentro):
    def __init__(self, id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida, turno, zona_asignada: str):
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida, turno)

        self.zona_asignada = zona_asignada

    @property

    def zona_asignada(self):
        return self.__zona_asignada

    @zona_asignada.setter

    def zona_asignada(self, zona_asignada):
        self.__zona_asignada = zona_asignada

    def cambiar_zona(self, zona: str):
        self.zona_asignada = zona

    def to_dict(self):
            return {            "id_persona": self.id_persona,
                                "nombre": self.nombre,
                                "apellidos": self.apellidos,
                                "telefono": self.telefono,
                                "email_corporativo": self.email_corporativo,
                                "email_personal": self.email_personal,
                                "fecha_ingreso": self.fecha_ingreso.isoformat() if self.fecha_ingreso else None,
                                "fecha_salida": self.fecha_salida.isoformat() if self.fecha_salida else None,
                                "turno": self.turno,
                                "zona_asignada":self.zona_asignada
                            }

class Asignatura:
    def __init__(self, id_asignatura, nombre, grupo, id_profesor_asignado):
        self.id_asignatura = id_asignatura
        self.nombre = nombre
        self.grupo = grupo
        self.id_profesor_asignado = id_profesor_asignado

    @property
    def id_asignatura(self):
        return self.__id_asignatura

    @id_asignatura.setter
    def id_asignatura(self, id_asignatura):
        self.__id_asignatura = id_asignatura

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre):
        self.__nombre = nombre

    @property
    def grupo(self):
        return self.__grupo

    @grupo.setter
    def grupo(self, grupo):
        self.__grupo = grupo

    @property
    def id_profesor_asignado(self):
        return self.__id_profesor_asignado

    @id_profesor_asignado.setter
    def id_profesor_asignado(self, id_profesor_asignado):
        self.__id_profesor_asignado = id_profesor_asignado

    def to_dict(self):
        return {
            "id_asignatura": self.id_asignatura,
            "nombre": self.nombre,
            "grupo": self.grupo,
            "id_profesor_asignado":  self.id_profesor_asignado
        }

class Nota:
    def __init__(self, curso_academico, id_alumno, grupo, id_asignatura,
                 trimestre_1, trimestre_2, evaluacion_final_1, evaluacion_final_2):
        self.curso_academico = curso_academico
        self.id_alumno = id_alumno
        self.grupo = grupo
        self.id_asignatura = id_asignatura
        self.trimestre_1 = trimestre_1
        self.trimestre_2 = trimestre_2
        self.evaluacion_final_1 = evaluacion_final_1
        self.evaluacion_final_2 = evaluacion_final_2

    @property
    def curso_academico(self):
        return self.__curso_academico

    @curso_academico.setter
    def curso_academico(self, curso_academico):
        self.__curso_academico = curso_academico

    @property
    def id_alumno(self):
        return self.__id_alumno

    @id_alumno.setter
    def id_alumno(self, id_alumno):
        self.__id_alumno = id_alumno

    @property
    def grupo(self):
        return self.__grupo

    @grupo.setter
    def grupo(self, grupo):
        self.__grupo = grupo

    @property
    def id_asignatura(self):
        return self.__id_asignatura

    @id_asignatura.setter
    def id_asignatura(self, id_asignatura):
        self.__id_asignatura = id_asignatura

    @property
    def trimestre_1(self):
        return self.__trimestre_1

    @trimestre_1.setter
    def trimestre_1(self, trimestre_1):
        self.__trimestre_1 = trimestre_1

    @property
    def trimestre_2(self):
        return self.__trimestre_2

    @trimestre_2.setter
    def trimestre_2(self, trimestre_2):
        self.__trimestre_2 = trimestre_2

    @property
    def evaluacion_final_1(self):
        return self.__evaluacion_final_1

    @evaluacion_final_1.setter
    def evaluacion_final_1(self, evaluacion_final_1):
        self.__evaluacion_final_1 = evaluacion_final_1

    @property
    def evaluacion_final_2(self):
        return self.__evaluacion_final_2

    @evaluacion_final_2.setter
    def evaluacion_final_2(self, evaluacion_final_2):
        self.__evaluacion_final_2 = evaluacion_final_2

    def to_dict(self) -> dict:
        return {
            "curso_academico": self.curso_academico,
            "id_alumno": self.id_alumno,
            "grupo": self.grupo,
            "id_asignatura": self.id_asignatura,
            "trimestre_1": self.trimestre_1,
            "trimestre_2": self.trimestre_2,
            "evaluacion_final_1": self.evaluacion_final_1,
            "evaluacion_final_2": self.evaluacion_final_2,
        }
    
class GestorInstituto:
    MIN_CONSERJES = 4
    MIN_LIMPIEZA = 6
    MIN_ALUMNOS = 10
    MAX_ALUMNOS = 20
    PLANTAS = ("planta baja", "planta 1", "planta 2")

    def __init__(self, file_path):
        self.file_path = file_path
        self.alumnos = []
        self.profesores = []
        self.conserjes = []
        self.limpieza = []
        self.asignaturas = []
        self.notas = []
        self.cargar_datos()

    @property
    def file_path(self):
        return self.__file_path

    @file_path.setter
    def file_path(self, file_path):
        self.__file_path = file_path

    @property
    def alumnos(self):
        return self.__alumnos

    @alumnos.setter
    def alumnos(self, alumnos):
        self.__alumnos = alumnos

    @property
    def profesores(self):
        return self.__profesores

    @profesores.setter
    def profesores(self, profesores):
        self.__profesores = profesores

    @property
    def conserjes(self):
        return self.__conserjes

    @conserjes.setter
    def conserjes(self, conserjes):
        self.__conserjes = conserjes

    @property
    def limpieza(self):
        return self.__limpieza

    @limpieza.setter
    def limpieza(self, limpieza):
        self.__limpieza = limpieza

    @property
    def asignaturas(self):
        return self.__asignaturas

    @asignaturas.setter
    def asignaturas(self, asignaturas):
        self.__asignaturas = asignaturas

    @property
    def notas(self):
        return self.__notas

    @notas.setter
    def notas(self, notas):
        self.__notas = notas

    def cargar_datos(self):
        with pd.ExcelFile(self.file_path, engine="openpyxl") as fichero:
            datos = {}
            for nombre_hoja in fichero.sheet_names:
                df = pd.read_excel(fichero,sheet_name=nombre_hoja)
                df = df.astype(object).where(pd.notna(df), None)
                datos[nombre_hoja] = df.to_dict(orient="records")
        
        # aqui voy recorriendo todas las claves de datos y haciendo los objetos con los argumentos de los diccionarios
        self.alumnos = [Alumno(**fila) for fila in datos["Alumnos"]]

        self.profesores = [Profesor(**fila) for fila in datos["Profesores"]]

        self.conserjes = [Conserje(**fila) for fila in datos["Conserjeria"]]

        self.limpieza = [PersonalLimpieza(**fila) for fila in datos["Limpieza"]]

        self.asignaturas = [Asignatura(**fila) for fila in datos["Asignaturas"]]

        self.notas = [Nota(**fila) for fila in datos["Notas"]]
    def guardar_datos(self):
        listas = [self.alumnos,self.profesores,self.conserjes,self.limpieza,self.asignaturas,self.notas]

        hojas = {
            "Alumnos": self.alumnos,
            "Profesores": self.profesores,
            "Conserjeria": self.conserjes,
            "Limpieza": self.limpieza,
            "Asignaturas": self.asignaturas,
            "Notas": self.notas,
        }

        with pd.ExcelWriter(self.file_path, engine="openpyxl") as fichero:
            for nombre_hoja, lista in hojas.items():
                datos = []
                for objeto in lista:
                    datos.append(objeto.to_dict())
                df = pd.DataFrame(datos)
                df.to_excel(fichero,sheet_name=nombre_hoja, index=False)
                

    # FUNCIONES DEL GESTOR LA MAYORÍA COPIADAS Y ADAPTADAS DE LA PROGRAMACIÓN ESTRUCTURADA

    def generar_id_secuencial(self, lista: list, prefijo: str, digitos: int = 2, grupo: str = "") -> str:
        prefijo_completo = prefijo + grupo[-1:]
        numeraciones = []

        for persona in lista:
            id_persona = str(persona.id_persona)
            if id_persona.startswith(prefijo_completo):
                parte_numerica = id_persona[len(prefijo_completo):]
                if len(parte_numerica) == digitos and parte_numerica.isdigit():
                    numeraciones.append(int(parte_numerica))

        siguiente = max(numeraciones, default=0) + 1
        return f"{prefijo_completo}{siguiente:0{digitos}d}"

    def matricular_asignaturas(self, id_alumno: str, grupo: str, curso: str) -> None:
        for asignatura in self.asignaturas:
            if asignatura.grupo == grupo:
                self.notas.append(Nota(
                    curso_academico=curso,
                    id_alumno=id_alumno,
                    grupo=grupo,
                    id_asignatura=asignatura.id_asignatura,
                    trimestre_1=None,
                    trimestre_2=None,
                    evaluacion_final_1=None,
                    evaluacion_final_2=None,
                ))
    def pedir_texto(self, mensaje: str) -> str:
        while True:
            texto = input(f"{mensaje}: ").strip()
            if texto:
                return texto
            print("No puede estar vacío.")

    def obtener_grupos(self) -> list[str]:
        grupos = []
        for asignatura in self.asignaturas:
            if asignatura.grupo not in grupos:
                grupos.append(asignatura.grupo)
        return sorted(grupos)

    def pedir_grupo(self) -> str:
        grupos = self.obtener_grupos()
        while True:
            grupo = input(f"Grupo ({'/'.join(grupos)}): ").strip().upper()
            if grupo in grupos:
                return grupo
            print("Grupo no válido.")

    def generar_email_corporativo(self, id_persona: str) -> str:
        return f"al{id_persona[3:]}@g.educaand.es"

    def alta_alumno(self) -> None:
        nombre = self.pedir_texto("Dime el nombre del alumno que quieras matricular").title()
        apellidos = self.pedir_texto("Dime los apellidos del alumno que quieras matricular").title()
        telefono = int(self.pedir_texto("Dime el teléfono del alumno a matricular"))
        email_personal = self.pedir_texto("Dime el email del alumno a matricular")
        grupo = self.pedir_grupo()

        id_alumno = self.generar_id_secuencial(self.alumnos, "ALU", grupo=grupo)
        email_corporativo = self.generar_email_corporativo(id_alumno)

        alumno = Alumno(
            id_persona=id_alumno,
            nombre=nombre,
            apellidos=apellidos,
            telefono=telefono,
            email_corporativo=email_corporativo,
            email_personal=email_personal,
            fecha_ingreso=date.today().isoformat(),
            fecha_salida=None,
            grupo_actual=grupo,
            curso_academico="2025-2026",
        )

        self.alumnos.append(alumno)
        self.matricular_asignaturas(id_alumno, grupo, alumno.curso_academico)

        print(f"Alumno dado de alta correctamente con id: {id_alumno}")

    def pedir_entero(self,mensaje, minimo, maximo):
    
        while True:
            
            texto = input(f"{mensaje} ({minimo}-{maximo}): ")
            
            try:
                
                valor = int(texto)
            
            except ValueError:
                
                print("Eso no es un número entero.")
                
                continue
            
            if minimo <= valor <= maximo:
                
                return valor
            
            print(f"Debe estar entre {minimo} y {maximo}.")
    # Para las alertas

    def formateo_alerta(self, alerta: str) -> str:
        return f"   [!] ALERTA: {alerta:<40}"

    def mostrar_alertas(self) -> None:
        print("[!] ALERTAS Y ESTADO DEL CENTRO")
        for alerta in self.obtener_alertas_sistema():
            print(self.formateo_alerta(alerta))
            
    def obtener_alertas_sistema(self) -> list[str]:
        alertas = [
            self._validar_personal_conserjeria(),
            self._validar_turno_conserjeria(),
            self._validar_personal_limpieza(),
            self._validar_turno_limpieza(),
            self._validar_planta_turno_limpieza(),
        ]
        alertas.extend(self._validar_grupos_alumnos())
        return [alerta for alerta in alertas if alerta]

    def _validar_personal_conserjeria(self) -> str:
        activos = [c for c in self.conserjes if c.es_activo()]
        if len(activos) < self.MIN_CONSERJES:
            return "Falta personal de conserjería"
        return ""

    def _validar_personal_limpieza(self) -> str:
        activos = [l for l in self.limpieza if l.es_activo()]
        if len(activos) < self.MIN_LIMPIEZA:
            return "Falta personal de limpieza"
        return ""

    def _validar_turno_conserjeria(self) -> str:
        activos = [c for c in self.conserjes if c.es_activo()]
        manana = len([c for c in activos if c.turno == "Mañana"])
        tarde = len([c for c in activos if c.turno == "Tarde"])
        if manana != 2 or tarde != 2:
            return "Los turnos de conserjería no están bien divididos"
        return ""

    def _validar_turno_limpieza(self) -> str:
        activos = [l for l in self.limpieza if l.es_activo()]
        manana = len([l for l in activos if l.turno == "Mañana"])
        tarde = len([l for l in activos if l.turno == "Tarde"])
        if manana != 3 or tarde != 3:
            return "Los turnos de limpieza no están bien divididos"
        return ""

    def _validar_planta_turno_limpieza(self) -> str:
        conteo = {(turno, planta): 0
                  for turno in ("Mañana", "Tarde")
                  for planta in self.PLANTAS}

        for limpiador in self.limpieza:
            if not limpiador.es_activo():
                continue
            planta = str(limpiador.zona_asignada).strip().lower()
            if (limpiador.turno, planta) in conteo:
                conteo[(limpiador.turno, planta)] += 1

        if any(cantidad == 0 for cantidad in conteo.values()):
            return "Zonas asignadas al personal de limpieza mal repartidas"
        return ""

    def _contar_alumnos_activos_por_grupo(self) -> dict[str, int]:
        grupos = {}
        for asignatura in self.asignaturas:
            grupos[str(asignatura.grupo).strip().upper()] = 0

        for alumno in self.alumnos:
            if alumno.es_activo():
                grupo = str(alumno.grupo_actual).strip().upper()
                grupos[grupo] = grupos.get(grupo, 0) + 1
        return grupos

    def _validar_grupos_alumnos(self) -> list[str]:
        errores = []
        for grupo, cantidad in self._contar_alumnos_activos_por_grupo().items():
            if cantidad < self.MIN_ALUMNOS:
                errores.append(f"Faltan alumnos en {grupo} ({cantidad}/{self.MIN_ALUMNOS} mínimo)")
            elif cantidad > self.MAX_ALUMNOS:
                errores.append(f"Sobran alumnos en {grupo} ({cantidad}/{self.MAX_ALUMNOS} máximo)")
        return errores

    def mostrar_menu_principal(self) -> None:
        print("=" * 60)
        print(f"{'SISTEMA DE GESTIÓN ACADÉMICA - INSTITUTO DAW':^60}")
        print("=" * 60)
        self.mostrar_alertas()
        print("=" * 60)
        print("1. Alta de Alumno")
        print("2. Alta de Profesor")
        print("3. Alta de Conserje")
        print("4. Alta de Personal de Limpieza")
        print("5. Baja de Alumno")
        print("6. Baja de Profesor")
        print("7. Baja de Conserje")
        print("8. Baja de Personal de Limpieza")
        print("9. Cambiar Turno (Conserjería / Limpieza)")
        print("10. Cambiar Zona Asignada (Personal de Limpieza)")
        print("11. Asignar Profesor a Asignatura")
        print("12. Introducir / Modificar Nota Individual")
        print("13. Introducción Masiva de Notas por Grupo")
        print("14. Imprimir Expediente de Alumno")
        print("15. Guardar Cambios y Salir")
        print("=" * 60)

    # Ahora para la validación de las notas
    def validar_requisitos_notas(self, grupo: str) -> list[str]:
        """Devuelve la lista de problemas del grupo; vacía si se pueden gestionar notas."""
        errores = []
        grupo = grupo.strip().upper()

        cantidad = self._contar_alumnos_activos_por_grupo().get(grupo, 0)
        if cantidad < self.MIN_ALUMNOS:
            errores.append(f"{grupo} tiene {cantidad} alumnos activos (mínimo {self.MIN_ALUMNOS})")
        elif cantidad > self.MAX_ALUMNOS:
            errores.append(f"{grupo} tiene {cantidad} alumnos activos (máximo {self.MAX_ALUMNOS})")

        for asignatura in self.asignaturas:
            if asignatura.grupo == grupo and not asignatura.id_profesor_asignado:
                errores.append(f"La asignatura {asignatura.id_asignatura} de {grupo} no tiene profesor asignado")

        return errores
    # ejecución del bucle del menú
    def ejecutar(self) -> None:
        while True:
            self.mostrar_menu_principal()
            opcion = self.pedir_entero("Elige una opción", 1, 15)

            match opcion:
                case 1:
                    self.alta_alumno()
                case 2:
                    #self.alta_profesor()
                    pass
                case 3:
                    #self.alta_conserje()
                    pass
                case 4:
                    #self.alta_limpieza()
                    pass
                case 5:
                    #self.baja_alumno()
                    pass
                case 6:
                    #self.baja_profesor()
                    pass
                case 7:
                    #self.baja_conserje()
                    pass
                case 8:
                    #self.baja_limpieza()
                    pass
                case 9:
                    #self.cambiar_turno()
                    pass
                case 10:
                    #self.cambiar_zona()
                    pass
                case 11:
                    #self.asignar_profesor_asignatura()
                    pass
                case 12:
                    #self.introducir_modificar_nota_individual()
                    pass
                case 13:
                    #self.introduccion_masiva_notas()
                    pass
                case 14:
                    #self.imprimir_expediente()
                    pass
                case 15:
                    self.guardar_datos()
                    break
        
    
gestor = GestorInstituto(FILE_PATH)

gestor.ejecutar()
# el resto del ejercicio se seguiría haciendo como hemos hecho en la programación estructurada, metiendo las funciones que hacen cosas dentro de la clase GestorInstituto que es donde todos los procedimientos que van realizando
# por ejemplo para la baja de alumnos sería añadir su fecha de salida mediante la función de baja de alumnos, para generar las alertas se usa las mismas funciones que programación estructurada pero contando de las listas de objetos
# no me dió tiempo a hacer más pero creo que está bastante completo el alta de un alumno y su escritura en el excel