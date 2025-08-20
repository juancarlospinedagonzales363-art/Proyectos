#Intregrantes Juan Carlos Pineda Gonzales / Luis Enrique Auqui Torres / Christian Luis Asencios Huerta
#Realizar una función que permita la carga de n alumnos. Por cada alumno se deberá preguntar el nombre completo y 
# permitir el ingreso de 3 notas. Las notas deben estar comprendidas entre 0 y 10. Devolver el listado de alumnos.
import pandas as pd

def cargar_alumnos():
    n = int(input("¿Cuántos alumnos deseas ingresar?: "))
    nombres = []
    nota1, nota2, nota3 = [], [], []

    for i in range(n):
        nombre = input(f'Ingrese nombres y apellidos completos del alumno {i+1}: ')
        nombres.append(nombre)

        # Pedir las 3 notas con validación
        for j in range(1, 4):
            while True:
                try:
                    nota = float(input(f"Nota {j} (0 a 10): "))
                    if 0 <= nota <= 10:
                        if j == 1:
                            nota1.append(nota)
                        elif j == 2:
                            nota2.append(nota)
                        else:
                            nota3.append(nota)
                        break
                    else:
                        print("La nota debe estar entre 0 y 10.")
                except ValueError:
                    print("Ingresa un número válido.")

    # Construir DataFrame
    dicx = {
        'Nombre': nombres,
        'Nota1': nota1,
        'Nota2': nota2,
        'Nota3': nota3
    }
    df = pd.DataFrame(dicx)

    # Calcular promedio y estado
    df["Promedio"] = df[["Nota1", "Nota2", "Nota3"]].mean(axis=1)
    df["Estado"] = df["Promedio"].apply(lambda x: "APROBADO" if x >= 4 else "DESAPROBADO")

    return df
# Mejor y peor alumno
def mejor_peor_promedio(df):
    # Encontrar el alumno con mayor promedio
    mejor = df.loc[df["Promedio"].idxmax()]
    # Encontrar el alumno con menor promedio
    peor = df.loc[df["Promedio"].idxmin()]

    print("\n Alumno con mejor promedio:")
    print(f"Nombre: {mejor['Nombre']}")

    print("\n Alumno con peor promedio:")
    print(f"Nombre: {peor['Nombre']}")

#buscar un alumno por nombre, siendo el nombre completo o parcial, y devuelva una lista con los n alumnos que 
# concuerden con ese nombre junto con todos sus datos, incluido el promedio de sus notas.
def buscar_alumno(df, nombre_buscar):
    # Filtrar alumnos cuyo nombre contenga el texto buscado (sin importar mayúsculas/minúsculas)
    resultado = df[df["Nombre"].str.contains(nombre_buscar, case=False, na=False)]

    if resultado.empty:
        print(f"\n No se encontró ningún alumno con '{nombre_buscar}'.")
    else:
        print(f"\n Resultados de la búsqueda por '{nombre_buscar}':")
        print(resultado)

    return resultado

# Programa principal
df_alumnos = cargar_alumnos()
print("\n Listado de alumnos:")
print(df_alumnos)
nombre_ingresado = input("\nIngrese el nombre del alumno a buscar: ")
resultado_busqueda = buscar_alumno(df_alumnos, nombre_ingresado)

# Cantidad de aprobados y desaprobados
aprobados = (df_alumnos["Estado"] == "APROBADO").sum()
desaprobados = (df_alumnos["Estado"] == "DESAPROBADO").sum()

print(f"\n Aprobados: {aprobados}")
print(f"Desaprobados: {desaprobados}")
mejor_peor_promedio(df_alumnos)