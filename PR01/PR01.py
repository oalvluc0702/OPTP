import pandas as pd
import pprint as p
FILE_PATH = "PR01 Datos.xlsx"
def cargar_datos():
    """ Carga los datos de la hoja que hay en el FILE_PATH y devuelve datos que es:
        dict[str:list[dict]]
    """
    with pd.ExcelFile(FILE_PATH,engine="openpyxl") as xls:
        datos = {}
        for nombre_hoja in xls.sheet_names:
            df = pd.read_excel(xls, sheet_name=nombre_hoja)
            df = df.fillna("")
            datos[nombre_hoja] = df.to_dict(orient="records")
    return datos
datos = cargar_datos()
def formateo_alerta(alerta: str) -> str:
    return f"   [!] ALERTA: {alerta:<40}"

def esta_activo(persona: dict) -> bool:
    fecha_salida = persona.get("fecha_salida")
    if fecha_salida is None:
        return True
    texto = str(fecha_salida).strip()
    return texto in ("", "nan", "NaT", "<NA>", "None")


def validar_personal_conserjería(datos: dict[str: list[dict[str: int | float | str]]]) -> str:
    activos = [c for c in datos["Conserjeria"] if esta_activo(c)]
    if len(activos) <= 4:
        return f"Falta personal de conserjería"
    return ""


def validar_personal_limpieza(datos: dict[str: list[dict[str: int | float | str]]]) -> str:
    activos = [l for l in datos["Limpieza"] if esta_activo(l)]
    if len(activos) <= 6:
        return f"Falta personal de limpieza"
    return ""


def validar_turno_conserjeria(datos: dict[str: list[dict[str: int | float | str]]]):
    mañana = 0
    tarde = 0
    lista_conserjes = datos["Conserjeria"]
    for conserje in lista_conserjes:
        if not esta_activo(conserje):
            continue
        turno = conserje["turno"].strip().lower()
        if turno == "mañana":
            mañana += 1
        elif turno == "tarde":
            tarde += 1
    if not mañana == 2 or not tarde == 2:
        return f"Los turnos de conserjería no estan bien divididos"
    return ""


def validar_turno_limpieza(datos: dict[str: list[dict[str: int | float | str]]]):
    mañana = 0
    tarde = 0
    lista_limpieza = datos["Limpieza"]
    for limpiador in lista_limpieza:
        if not esta_activo(limpiador):
            continue
        turno = limpiador["turno"].strip().lower()
        if turno == "mañana":
            mañana += 1
        elif turno == "tarde":
            tarde += 1
    if not mañana == 3 or not tarde == 3:
        return f"Los turnos de limpieza no están bien divididos"
    return ""


def validar_planta_turno_limpieza(datos: dict[str: list[dict[str: int | float | str]]]):
    conteo = {
        ("mañana", "planta baja"): 0,
        ("mañana", "planta 1"): 0,
        ("mañana", "planta 2"): 0,
        ("tarde", "planta baja"): 0,
        ("tarde", "planta 1"): 0,
        ("tarde", "planta 2"): 0,
    }

    for limpiador in datos.get("Limpieza", []):
        fecha_salida = limpiador.get("fecha_salida")
        if fecha_salida is not None and str(fecha_salida).strip() not in ("", "nan", "NaT"):
            continue

        turno = str(limpiador.get("turno", "")).strip().lower()
        planta = str(limpiador.get("zona_asignada", "")).strip().lower()

        if (turno, planta) in conteo:
            conteo[(turno, planta)] += 1

    if any(cant == 0 for cant in conteo.values()):
        return f"Zonas asignadas al personal limpieza mal repartidos:"

    if any(cant != 1 for cant in conteo.values()):
        return f"Zonas asignadas al personal limpieza mal repartidos:"
    return f"" 

def generar_lista_alertas(datos):
    lista_alertas = []
    lista_alertas.append(validar_personal_conserjería(datos))
    lista_alertas.append(validar_turno_conserjeria(datos))
    lista_alertas.append(validar_personal_limpieza(datos))
    lista_alertas.append(validar_turno_limpieza(datos))
    lista_alertas.append(validar_planta_turno_limpieza(datos))
    return lista_alertas
def alerta_principal(datos):
    lista_alertas = generar_lista_alertas(datos)
    print(f"[!] ALERTAS Y ESTADO DEL CENTRO")
    for alerta in lista_alertas:
        print(formateo_alerta(alerta))


def validar_correo_alumno(email_corporativo: str) -> bool:
    return email_corporativo.strip().endswith("@g.educaand.es")
def mostrar_menu_principal():
    print("=" * 60)
    print(f"{'SISTEMA DE GESTIÓN ACADÉMICA - INSTITUTO DAW':^60}")
    print("=" * 60)
    alerta_principal(datos)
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

def pedir_entero(mensaje, minimo, maximo):
    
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

while True:
    mostrar_menu_principal()
    opcion = pedir_entero("Seleccione una opción",1,15)
    match (opcion):
        case 1:
            pass
        case 2:
            pass
        case 15:
            break