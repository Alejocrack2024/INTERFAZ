import csv
import os

archivo_csv = "datospersona.csv"

def separar_nombre_y_apellido(nombre_completo):
    partes = nombre_completo.split()
    if len(partes) < 2:
        return nombre_completo, ""
    nombre = " ".join(partes[:-1])
    apellido = partes[-1]
    return apellido, nombre

def ordenar_apellido_nombre(nombre_completo):
    apellido, nombre = separar_nombre_y_apellido(nombre_completo)
    return f"{apellido}, {nombre}"

def ordenar_apellido_nombre_edad_cuadro(nombre_completo, edad, cuadro):
    apellido, nombre = separar_nombre_y_apellido(nombre_completo)
    return f"{apellido}, {nombre}, {edad}, {cuadro}"

if not os.path.isfile(archivo_csv):
    print(f"El archivo '{archivo_csv}' no existe.")
else:
    with open(archivo_csv, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for fila in reader:
            resultado = ordenar_apellido_nombre_edad_cuadro(
                fila["nombre"],
                fila["edad"],
                fila["cuadro"]
            )
            print(resultado)

def SplitNombres( nombre ):
    tockens = nombre.split()
    names = []
    especial_tockens = ["de", "del", "la", "las", "los"]
    prev = ""
    for tocken in tockens:
        _tocken = tocken.lower()
        if _tocken in especial_tockens:
            prev += tocken + " "
        else:
            names.append(prev + tocken)
            prev = ""
    num_nombres = len(names)
    nombres, apellido1, apellido2 = "", "", ""

    