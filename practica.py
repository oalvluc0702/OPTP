from datetime import date
import pandas as pd
FILE_PATH = "PR01 Datos.xlsx"
class Alumno:
    def __init__(self, id_persona, nombre, apellidos, telefono, email_corporativo,email_personal,fecha_ingreso,fecha_salida,grupo_actual, curso_academico ):
        self.id_persona = id_persona
        self.nombre = nombre
        self.apellidos = apellidos
        self.telefono = telefono
        self.email_corporativo = email_corporativo
        self.email_personal = email_personal
        self.fecha_ingreso = fecha_ingreso
        self.fecha_salida = fecha_salida
        self.grupo_actual = grupo_actual
        self.curso_academico = curso_academico

    def to_dict(self):
        return {
            "id_persona":self.id_persona,
            "nombre":self.nombre,
            "apellidos":self.apellidos,
            "telefono":self.telefono,
            "email_corporativo":self.email_corporativo,
            "email_personal":self.email_personal,
            "fecha_ingreso":self.fecha_ingreso,
            "fecha_salida": self.fecha_salida,
            "grupo_actual": self.grupo_actual,
            "curso_academico": self.curso_academico
        }
class GestorInstituto:
    def __init__(self, file_path):
        self.file_path = file_path
        self.alumnos = []
        self.cargar_datos()

    def cargar_datos(self):
        with pd.ExcelFile(self.file_path,engine="openpyxl") as fichero:
            datos = {}
            for nombre_hoja in fichero.sheet_names:
                df = pd.read_excel(fichero,sheet_name=nombre_hoja)
                df = df.astype(object).where(pd.notna(df), None)
                datos[nombre_hoja] = df.to_dict(orient="records")

        self.alumnos = [Alumno(**fila) for fila in datos["Alumnos"]]

    def guardar_datos(self):
        datos = []
        for alumno in self.alumnos:
            datos.append(alumno.to_dict())

        df_guardar = pd.DataFrame(datos)    

        with pd.ExcelWriter(self.file_path,engine="openpyxl") as fichero:
            df_guardar.to_excel(fichero,sheet_name="Alumnos",index=False)

    def generar_id(self, grupo):
        prefijo = "ALU" + grupo[-1]
        numeros = []
        for alumno in self.alumnos:
            if alumno.id_persona.startswith(prefijo):
                numeros.append(int(alumno.id_persona[len(prefijo):]))
        siguiente = max(numeros, default=0) + 1
        return f"{prefijo}{siguiente:02d}"
    def alta_alumno(self):
        nombre = input("Nombre: ").strip().title()
        apellidos = input("Apellidos: ").strip().title()
        telefono = int(input("Teléfono: "))
        email_personal = input("Email personal: ").strip()
        grupo = input("Grupo (DAW1/DAW2): ").strip().upper()

        id_persona = self.generar_id(grupo)

        alumno = Alumno(
            id_persona=id_persona,
            nombre=nombre,
            apellidos=apellidos,
            telefono=telefono,
            email_corporativo=f"{id_persona.lower()}@instituto.es",
            email_personal=email_personal,
            fecha_ingreso=date.today().isoformat(),
            fecha_salida=None,
            grupo_actual=grupo,
            curso_academico="2025-2026",
        )

        self.alumnos.append(alumno)
        print(f"Alumno dado de alta con id {id_persona}")

gestor = GestorInstituto(FILE_PATH)

gestor.alta_alumno()
gestor.guardar_datos()

            

