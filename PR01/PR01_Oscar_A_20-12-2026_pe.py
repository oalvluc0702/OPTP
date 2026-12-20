import pandas as pd
import pprint as p
from datetime import date
FILE_PATH = "PR01 Datos.xlsx"
def cargar_datos() -> dict[str, list[dict]]:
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
def obtener_grupos(datos: dict[str, list[dict]]) -> list[str]:
    grupos = []
    for asignatura in datos["Asignaturas"]:
        grupo = str(asignatura["grupo"]).strip().upper()
        if grupo not in grupos:
            grupos.append(grupo)
    return grupos

def formateo_alerta(alerta: str) -> str:
    return f"   [!] ALERTA: {alerta:<40}"

def esta_activo(persona: dict) -> bool:
    fecha_salida = persona.get("fecha_salida")
    if fecha_salida is None:
        return True
    texto = str(fecha_salida).strip()
    return texto in ("", "nan", "NaT", "<NA>", "None")


def validar_personal_conserjería(datos: dict[str, list[dict]]) -> str:
    activos = [c for c in datos["Conserjeria"] if esta_activo(c)]
    if len(activos) < 4:
        return f"Falta personal de conserjería"
    return ""


def validar_personal_limpieza(datos: dict[str, list[dict]]) -> str:
    activos = [l for l in datos["Limpieza"] if esta_activo(l)]
    if len(activos) < 6:
        return f"Falta personal de limpieza"
    return ""


def validar_turno_conserjeria(datos: dict[str, list[dict]]):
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


def validar_turno_limpieza(datos: dict[str, list[dict]]):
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


def validar_planta_turno_limpieza(datos: dict[str, list[dict]]) -> str:
    conteo = {
        ("mañana", "planta baja"): 0,
        ("mañana", "planta 1"): 0,
        ("mañana", "planta 2"): 0,
        ("tarde", "planta baja"): 0,
        ("tarde", "planta 1"): 0,
        ("tarde", "planta 2"): 0,
    }

    for limpiador in datos["Limpieza"]:
        if not esta_activo(limpiador):
            continue

        turno = str(limpiador.get("turno", "")).strip().lower()
        planta = str(limpiador.get("zona_asignada", "")).strip().lower()

        if (turno, planta) in conteo:
            conteo[(turno, planta)] += 1

    if any(cant == 0 for cant in conteo.values()):
        return f"Zonas asignadas al personal limpieza mal repartidos:"
    
    return f"" 

def validar_grupos_alumnos(datos: dict[str, list[dict]]) -> list[str]:
    lista_errores = []
    grupos = {}

    # Grupos que existen según las asignaturas
    for asignatura in datos["Asignaturas"]:
        clave = str(asignatura["grupo"]).strip().upper()
        grupos[clave] = 0

    # Contar alumnos activos por grupo
    for alumno in datos["Alumnos"]:
        if not esta_activo(alumno):
            continue
        grupo = str(alumno["grupo_actual"]).strip().upper()
        grupos[grupo] = grupos.get(grupo, 0) + 1

    # Generar alertas
    for grupo, cantidad in grupos.items():
        if cantidad < 10:
            lista_errores.append(f"Faltan alumnos en {grupo} ({cantidad}/10 mínimo)")
        elif cantidad > 20:
            lista_errores.append(f"Sobran alumnos en {grupo} ({cantidad}/20 máximo)")

    return lista_errores

    

def generar_lista_alertas(datos: dict[str, list[dict]]) -> list[str]:
    alertas = [
        validar_personal_conserjería(datos),
        validar_turno_conserjeria(datos),
        validar_personal_limpieza(datos),
        validar_turno_limpieza(datos),
        validar_planta_turno_limpieza(datos)

]
    alertas.extend(validar_grupos_alumnos(datos))
    return [alerta for alerta in alertas if alerta]

def alerta_principal(datos):
    lista_alertas = generar_lista_alertas(datos)
    print(f"[!] ALERTAS Y ESTADO DEL CENTRO")
    for alerta in lista_alertas:
        print(formateo_alerta(alerta))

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


def generar_email_corporativo(id_persona: str) -> str:
    return f"al{id_persona[3:]}@g.educaand.es"


def pedir_zona() -> str:
    zonas = ["Planta Baja", "Planta 1", "Planta 2"]

    while True:
        print("\nZonas disponibles:")
        for numero, zona in enumerate(zonas, start=1):
            print(f"{numero}. {zona}")

        opcion = pedir_texto("Elige una zona (1-3)").strip()

        if opcion in ["1", "2", "3"]:
            return zonas[int(opcion) - 1]

        print("Opción no válida")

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
def pedir_texto(mensaje: str) -> str:
    while True:
        texto = input(f"{mensaje}: ").strip()
        if texto:
            return texto
        print("No puede estar vacío.")

def pedir_grupo(datos: dict[str, list[dict]]) -> str:
    grupos = obtener_grupos(datos)
    while True:
        grupo = input(f"Grupo ({'/'.join(grupos)}): ").strip().upper()
        if grupo in grupos:
            return grupo
        print("Grupo no válido.")

def generar_id_secuencial(datos: dict[str, list[dict]], hoja: str, prefijo: str, digitos: int = 2, grupo: str ='') -> str:

    numeraciones = []

    # ponemos el número del grupo al prefijo una sola vez
    prefijo = prefijo + grupo[-1:]

    for persona in datos[hoja]:
        id_persona = str(persona["id_persona"])
        # si el id empieza por el prefijo, es del tipo de persona y grupo que buscamos
        if id_persona.startswith(prefijo):
            # sacamos la parte numérica desde la longitud del prefijo hasta el final
            parte_numerica = id_persona[len(prefijo):]
            # la pasamos a número para poder sumar
            numero = int(parte_numerica)

            # la añadimos a la lista de numeraciones para luego sacar el max y sumarle 1
            numeraciones.append(numero)

    # sacamos el siguiente con el max más 1, si la lista está vacía, default pone 0
    siguiente = max(numeraciones, default=0) + 1

    # formateamos el id con los dígitos indicados siempre, por si sale 1 que sea 01 (o 001 con 3 dígitos)
    return f"{prefijo}{siguiente:0{digitos}d}"

def pedir_turno() -> str:
    while True:
        turno = input("Turno (Mañana/Tarde): ").strip().capitalize()
        if turno in ("Mañana", "Tarde"):
            return turno
        print("Turno no válido.")

def pedir_zona() -> str:
    zonas = ("Planta Baja", "Planta 1", "Planta 2")
    while True:
        texto = input("Zona (Planta Baja/Planta 1/Planta 2): ").strip().lower()
        for zona in zonas:
            if texto == zona.lower():
                return zona
        print("Zona no válida.")
def alta_alumno(datos: dict[str, list[dict]]):
    nombre = pedir_texto("Dime el nombre del alumno que quieras matricular").title()
    apellidos = pedir_texto("Dime los apellidos del alumno que quieras matricular").title()
    telefono = int(pedir_texto("Dime el teléfono del alumno a matricular"))
    email_personal = pedir_texto("Dime el email del alumno a matricular")
    grupo = pedir_grupo(datos)

    id_alumno = generar_id_secuencial(datos, "Alumnos","ALU",grupo=grupo)
    email_corporativo = generar_email_corporativo(id_alumno)

    alumno = {
        "id_persona": id_alumno,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": email_corporativo,
        "email_personal": email_personal,
        "fecha_ingreso": date.today().isoformat(),
        "fecha_salida": "",
        "grupo_actual": grupo,
        "curso_academico": "2025-2026",
    }
    if alumno:
        datos["Alumnos"].append(alumno)

        matricular_asignaturas(datos,id_alumno,grupo,alumno["curso_academico"])

        print(f"Alumno dado de alta correctamente con id: {id_alumno}")

def matricular_asignaturas(datos: dict[str, list[dict]], id_alumno: str,
                           grupo: str, curso: str) -> None:
    # cogemos de los datos las asignaturas del grupo del alumno
    asignaturas = [
        asignatura["id_asignatura"]
        for asignatura in datos["Asignaturas"]
        if asignatura["grupo"] == grupo
    ]

    if not asignaturas:
        print(f"Aviso: no hay asignaturas para el grupo {grupo}.")

    for id_asignatura in asignaturas:
        datos["Notas"].append({
            "curso_academico": curso,
            "id_alumno": id_alumno,
            "grupo": grupo,
            "id_asignatura": id_asignatura,
            "trimestre_1": "",
            "trimestre_2": "",
            "evaluacion_final_1": "",
            "evaluacion_final_2": "",
        })

def generar_email_profesor(datos: dict[str, list[dict]], nombre: str, apellidos: str) -> str:
    # tabla para quitar tildes y ñ
    sustituciones = str.maketrans("áéíóúüñ", "aeiouun")

    # inicial del nombre + primer apellido
    primer_apellido = apellidos.split()[0]
    base = f"{nombre[0]}{primer_apellido}".lower().translate(sustituciones)

    existentes = []
    for profesor in datos["Profesores"]:
        correo = str(profesor["email_corporativo"]).lower()
        existentes.append(correo)

    email = f"{base}@g.educaand.es"
    contador = 2
    # si ya existe añadimos un número
    while email in existentes:
        email = f"{base}{contador}@g.educaand.es"
        contador += 1
    return email

def obtener_asignaturas_profesor(profesor: dict) -> list:
    texto = str(profesor["asignaturas_impartidas"]).strip()
    asignaturas = []
    if texto == "":
        return asignaturas
    for parte in texto.split(","):
        asignaturas.append(parte.strip())
    return asignaturas

def alta_profesor(datos: dict[str, list[dict]]) -> None:
    nombre = pedir_texto("Nombre")
    apellidos = pedir_texto("Apellidos")
    telefono = int(pedir_texto("Teléfono"))
    email_personal = pedir_texto("Email personal")

    id_persona = generar_id_secuencial(datos, "Profesores", "PROF")
    email_corporativo = generar_email_profesor(datos,nombre,apellidos)

    profesor = {
        "id_persona": id_persona,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": email_corporativo,
        "email_personal": email_personal,
        "fecha_ingreso": date.today().isoformat(),
        "fecha_salida": "",
        "curso_academico": "2025-2026",
        "asignaturas_impartidas": "",                                 
    }
    datos["Profesores"].append(profesor)
    print(f"Profesor dado de alta con id {id_persona}.")

def alta_conserje(datos: dict[str, list[dict]]) -> None:
    nombre = pedir_texto("Nombre")
    apellidos = pedir_texto("Apellidos")
    telefono = int(pedir_texto("Teléfono"))
    email_personal = pedir_texto("Email personal")
    turno = pedir_turno()

    id_persona = generar_id_secuencial(datos, "Conserjeria", "CNS", 3)

    conserje = {
        "id_persona": id_persona,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": "N/A",
        "email_personal": email_personal,
        "fecha_ingreso": date.today().isoformat(),
        "fecha_salida": "",
        "turno": turno,
    }
    datos["Conserjeria"].append(conserje)
    print(f"Conserje dado de alta con id {id_persona}, turno de {turno.lower()}.")

def alta_limpieza(datos: dict[str, list[dict]]) -> None:
    nombre = pedir_texto("Nombre")
    apellidos = pedir_texto("Apellidos")
    telefono = int(pedir_texto("Teléfono"))
    email_personal = pedir_texto("Email personal")
    turno = pedir_turno()
    zona_asignada = pedir_zona()

    id_persona = generar_id_secuencial(datos, "Limpieza", "LMP", 3)

    limpiador = {
        "id_persona": id_persona,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": "N/A",
        "email_personal": email_personal,
        "fecha_ingreso": date.today().isoformat(),
        "fecha_salida": "",
        "turno": turno,
        "zona_asignada": zona_asignada,
    }
    datos["Limpieza"].append(limpiador)
    print(f"Personal de limpieza dado de alta con id {id_persona}, turno de {turno.lower()}.")

def baja_persona(datos: dict[str, list[dict]], id_persona: str, hoja: str):

    persona = [persona for persona in datos[hoja] if persona["id_persona"] == id_persona]

    if persona:
        persona_encontrada = persona[0]
    else:
        print("Esa persona no se ha encontrado")
        return
    
    if persona_encontrada["fecha_salida"]:
        print("Esa persona ya está dada de baja")
        return

    persona_encontrada["fecha_salida"] = date.today().isoformat()
    print(f"La persona {persona_encontrada['nombre']} ha sido dada de baja con fecha {persona_encontrada['fecha_salida']}")
    
def listar_y_dar_de_baja(datos: dict[str, list[dict]], hoja: str, tipo: str) -> None:
    print(f"\n--- {tipo}: personas de alta ---")
    for persona in datos[hoja]:
        if not persona["fecha_salida"]:
            print(f"{persona['id_persona']} - {persona['nombre']} {persona['apellidos']}")

    id_persona = pedir_texto("Id de la persona a dar de baja").strip().upper()
    baja_persona(datos, id_persona, hoja)

def baja_alumno(datos: dict[str, list[dict]]) -> None:
    listar_y_dar_de_baja(datos, "Alumnos", "Alumnado")

def baja_profesor(datos: dict[str, list[dict]]) -> None:
    listar_y_dar_de_baja(datos, "Profesores", "Profesorado")


def baja_conserje(datos: dict[str, list[dict]]) -> None:
    listar_y_dar_de_baja(datos, "Conserjeria", "Conserjería")


def baja_limpieza(datos: dict[str, list[dict]]) -> None:
    listar_y_dar_de_baja(datos, "Limpieza", "Limpieza")

def cambiar_turno(datos: dict[str, list[dict]]) -> None:
    hojas = ["Conserjeria","Limpieza"]

    for hoja in hojas:
        print(f"\n--- {hoja}: personas disponibles ---")
        for persona in datos[hoja]:
            if not persona["fecha_salida"]:
                print(f"{persona['id_persona']} - Nombre y apellidos: {persona['nombre']} {persona['apellidos']} - Turno: {persona['turno']}")

    id_pedido = pedir_texto("Dime el id de la persona que quieres cambiar el turno").strip().upper()
    coincidencias = [persona for hoja in hojas for persona in datos[hoja] if persona["id_persona"] == id_pedido and not persona["fecha_salida"]]

    if not coincidencias:
        print("Esa persona no se ha encontrado")
        return
    
    persona_encontrada = coincidencias[0]

    turno = pedir_turno()

    persona_encontrada["turno"] = turno

    print(f"Se ha cambiado el turno de {persona_encontrada['nombre']} con id {persona_encontrada['id_persona']} a {turno}")

def cambiar_zona(datos: dict[str, list[dict]]) -> None:
    print("\n--- Limpieza: personas disponibles ---")
    for persona in datos["Limpieza"]:
        if not persona["fecha_salida"]:
            print(f"{persona['id_persona']} - Nombre y apellidos: {persona['nombre']} {persona['apellidos']} - Zona: {persona['zona_asignada']}")

    id_pedido = pedir_texto("Dime el id de la persona a la que quieres cambiar la zona").strip().upper()
    coincidencias = [persona for persona in datos["Limpieza"] if persona["id_persona"] == id_pedido and not persona["fecha_salida"]]

    if not coincidencias:
        print("Esa persona no se ha encontrado")
        return

    persona_encontrada = coincidencias[0]
    zona = pedir_zona()
    persona_encontrada["zona_asignada"] = zona

    print(f"Se ha cambiado la zona de {persona_encontrada['nombre']} con id {persona_encontrada['id_persona']} a {zona}")

def pedir_asignatura(datos: dict[str, list[dict]]) -> str | None:
    disponibles = [a["id_asignatura"] for a in datos["Asignaturas"] if not a["id_profesor_asignado"]]

    for asignatura in datos["Asignaturas"]:
        texto = f"{asignatura['id_asignatura']} (disponible)" if not asignatura["id_profesor_asignado"] else f"{asignatura['id_asignatura']} (no disponible)"
        print(texto)
    if not disponibles:
        print("No hay asignaturas disponibles")
        return None
    
    while True:
        id_asignatura = input("Escribe el nombre de la asignatura que quieras y esté disponible").strip().upper()

        if id_asignatura in disponibles:
            return id_asignatura

        print("La asignatura no existe o no está disponible")

def contar_asignaturas(datos: dict[str, list[dict]], id_profesor: str) -> int:
    return len([a for a in datos["Asignaturas"] if a["id_profesor_asignado"] == id_profesor])

def asignar_profesor(datos: dict[str, list[dict]], id_profesor: str, id_asignatura: str) -> None:
    for asignatura in datos["Asignaturas"]:
        if asignatura["id_asignatura"] == id_asignatura:
            asignatura["id_profesor_asignado"] = id_profesor
            break

    for profesor in datos["Profesores"]:
        if profesor["id_persona"] == id_profesor:
            asignaturas = obtener_asignaturas_profesor(profesor)
            asignaturas.append(id_asignatura)
            profesor["asignaturas_impartidas"] = ", ".join(asignaturas)
            break



def asignar_profesor_asignatura(datos: dict[str, list[dict]]) -> None:
    profesores = [p for p in datos["Profesores"] if esta_activo(p)]

    if not profesores:
        print("No hay profesores activos.")
        return

    for index, profesor in enumerate(profesores, start=1):
        print(f"{index}. {profesor['id_persona']} - {profesor['nombre']} ({len(obtener_asignaturas_profesor(profesor))}) asignaturas)")

    while True:
        indice_profesor = pedir_entero("Dime qué profesor quieres elegir (número de la lista)", 1, len(profesores))
        profesor = profesores[indice_profesor - 1]

        if obtener_asignaturas_profesor(profesor) >= 4:
            print("Ese profesor tiene el máximo de asignaturas asignadas")
        else:
            id_profesor = profesor["id_persona"]
            break

    id_asignatura = pedir_asignatura(datos)

    if id_asignatura is None:
        return

    asignar_profesor(datos, id_profesor, id_asignatura)
    print(f"Asignatura {id_asignatura} asignada a {id_profesor}")

def validar_grupo(grupo: str, errores: list[str]) -> bool:
    for error in errores:
        if grupo in error:
            return True
    return False

def validar_asignatura_elegida(lista_asignaturas: list[dict], asignatura_elegida: str) -> bool:
    for asignatura in lista_asignaturas:
        if asignatura_elegida == asignatura["id_asignatura"]:
            return True
    return False

def tiene_nota(nota) -> bool:
    return nota is not None and nota != ""

def mostrar_convocatorias() -> list[str]:
    convocatorias = ["Trimestre 1",
                     "Trimestre 2",
                     "Evaluación Final 1",
                     "Evaluación Final 2"]
    for numero, nombre in enumerate(convocatorias, start=1):
        print(f"{numero}. {nombre}")

    # esta función convierte "Trimestre 1" en "trimestre_1" y "Evaluación Final 1" en "evaluacion_final_1" para luego poder pasarlo a datos con mayor facilidad

    return list(map(lambda convocatoria: "_".join(convocatoria.split()).lower().replace("ó","o"), convocatorias))

def pedir_nota() -> float:
    while True:
        texto = input("Nota (0-10): ").strip().replace(",", ".")
        try:
            valor = float(texto)
        except ValueError:
            print("Eso no es un número.")
            continue

        if 0 <= valor <= 10:
            return int(valor) if valor.is_integer() else valor

        print("La nota debe estar entre 0 y 10.")

def modificar_nota(datos: dict[str, list[dict]], convocatoria: str, id_alumno: str, id_asignatura: str) -> None:

    for fila in datos["Notas"]:

        if fila["id_alumno"] == id_alumno and fila["id_asignatura"] == id_asignatura:

            if tiene_nota(fila[convocatoria]):

                print(f"Nota actual: {fila[convocatoria]}")

                respuesta = input("¿Desea modificarla? (S/N): ").strip().upper()

                if respuesta != "S":

                    print("No se ha modificado la nota.")
                    return

            fila[convocatoria] = pedir_nota()

            print(f"Nota guardada: {fila[convocatoria]}")
            return

    print("Ese alumno no está matriculado en esa asignatura.")

def introducir_modificar_nota_individual(datos: dict[str, list[dict]]) -> None:
    validacion_grupo = validar_grupos_alumnos(datos)

    while True:
        grupo = pedir_grupo(datos)
        if not validar_grupo(grupo, validacion_grupo):
            break
        print("Ese grupo tiene errores de validación. Elige otro.")

    alumnos_por_grupo = [a for a in datos["Alumnos"] if a["grupo_actual"] == grupo]

    if not alumnos_por_grupo:
        print("Ese grupo no tiene alumnos.")
        return

    for index, alumno in enumerate(alumnos_por_grupo,start=1):
        print(f"{index}. {alumno['id_persona']} - {alumno['nombre']} {alumno['apellidos']}")

    index_alumno = pedir_entero("Numero de alumno",1,len(alumnos_por_grupo))

    alumno = alumnos_por_grupo[index_alumno -1]

    asignaturas_por_grupo = [asignatura for asignatura in datos["Asignaturas"] if asignatura["grupo"] == grupo]


    for asignatura in asignaturas_por_grupo:
        print(f"id: {asignatura['id_asignatura']}")
    while True:

        asignatura_elegida = pedir_texto("Id de la asignatura a elegir").strip().upper()

        if validar_asignatura_elegida(asignaturas_por_grupo,asignatura_elegida):
            break

        print("Esa asignatura no pertenece a las asignaturas del grupo o directamente no existe")

    convocatorias = mostrar_convocatorias()

    opcion = pedir_entero("¿Cuál quieres elegir?",1,4)

    modificar_nota(datos,convocatorias[opcion - 1], alumno["id_persona"], asignatura_elegida)

            
    
        
    

def guardar_datos(datos):
    try:
        with pd.ExcelWriter(FILE_PATH, mode="w", engine="openpyxl") as xls:
            for nombre_hoja, lista_dicts in datos.items():
                df = pd.DataFrame(lista_dicts)
                df.to_excel(xls,sheet_name=nombre_hoja,index=False)
        print("Se han guardado los datos")
    except:
        print("No se ha podido guardar los datos")

   
        
print(datos["Notas"])
while True:
    mostrar_menu_principal()
    opcion = pedir_entero("Seleccione una opción",1,15)
    match (opcion):
        case 1:
            alta_alumno(datos)
        case 2:
            alta_profesor(datos)
        case 3:
            alta_conserje(datos)
        case 4:
            alta_limpieza(datos)
        case 5:
            baja_alumno(datos)
        case 6:
            baja_profesor(datos)
        case 7:
            baja_conserje(datos)
        case 8:
            baja_limpieza(datos)
        case 9:
            cambiar_turno(datos)
        case 10:
            cambiar_zona(datos)
        case 11:
            asignar_profesor_asignatura(datos)
        case 12:
            introducir_modificar_nota_individual(datos)
        case 15:
            guardar_datos(datos)
            break