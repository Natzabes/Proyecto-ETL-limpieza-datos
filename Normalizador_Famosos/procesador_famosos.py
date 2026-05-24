import pandas as pd
from datetime import datetime
import os

# Función que intenta convertir una fecha
# utilizando distintos formatos posibles
def normalizar_fecha(fecha_texto):

    formatos = [
        "%Y/%m/%d",
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d/%m/%Y"
    ]

    # Recorre cada formato intentando convertir la fecha
    for formato in formatos:

        try:

            fecha = datetime.strptime(fecha_texto, formato)

            return fecha

        except:

            # Si el formato falla, continúa con el siguiente
            pass

    # Retorna None si la fecha no es válida
    return None

# Calcula la edad actual según la fecha de nacimiento
def calcular_edad(fecha):

    hoy = datetime.today()

    edad = hoy.year - fecha.year

    # Ajusta la edad si aún no cumple años este año
    if (hoy.month, hoy.day) < (fecha.month, fecha.day):

        edad -= 1

    return edad

# Verifica si hoy corresponde al cumpleaños
def es_cumpleanos(fecha):

    hoy = datetime.today()

    return hoy.day == fecha.day and hoy.month == fecha.month

# Función principal que procesa el archivo de famosos
def procesar_archivo_famosos(ruta):

    try:

        # Lista para almacenar mensajes del log
        log = []

        # Lista para almacenar registros procesados
        registros = []

        # Contador de fechas inválidas
        fechas_invalidas = 0

        # Abre el archivo TXT
        with open(ruta, "r", encoding="utf-8") as archivo:

            lineas = archivo.readlines()

        # Recorre cada línea del archivo
        for linea in lineas:

            linea = linea.strip()

            # Ignora líneas vacías
            if not linea:
                continue

            # Divide nombre y fecha usando el último " - "
            partes = linea.rsplit(" - ", 1)

            # Verifica que la línea tenga el formato correcto
            if len(partes) != 2:
                continue

            # Limpieza y normalización del nombre
            nombre = partes[0].strip().upper()

            # Elimina numeraciones iniciales tipo "1. "
            nombre = nombre.split(". ", 1)[-1]

            nombre = nombre.strip().upper()

            # Obtiene el texto de la fecha
            fecha_texto = partes[1]

            # Intenta convertir la fecha
            fecha = normalizar_fecha(fecha_texto)

            # Si la fecha es válida
            if fecha:

                # Convierte la fecha al formato chileno
                fecha_formateada = fecha.strftime("%d-%m-%Y")

                # Calcula edad
                edad = calcular_edad(fecha)

                # Verifica cumpleaños
                cumple = "SI" if es_cumpleanos(fecha) else "NO"

            else:

                # Valores por defecto para fechas inválidas
                fecha_formateada = "FECHA INVALIDA"

                edad = "N/A"

                cumple = "N/A"

                fechas_invalidas += 1

            # Agrega registro procesado
            registros.append({

                "NOMBRE": nombre,

                "FECHA_NACIMIENTO": fecha_formateada,

                "EDAD": edad,

                "CUMPLEANOS": cumple
            })

        # Convierte registros a DataFrame
        df = pd.DataFrame(registros)

        # Cantidad antes de eliminar duplicados
        antes = len(df)

        # Elimina registros duplicados
        df = df.drop_duplicates()

        # Cantidad final
        despues = len(df)

        # Agrega información al log
        log.append(f"Registros antes: {antes}")

        log.append(f"Registros después: {despues}")

        log.append(f"Duplicados eliminados: {antes - despues}")

        log.append(f"Fechas inválidas detectadas: {fechas_invalidas}")

        # Ordena alfabéticamente por nombre
        df = df.sort_values(by="NOMBRE").reset_index(drop=True)

        # Crea carpetas necesarias
        os.makedirs("outputs", exist_ok=True)

        os.makedirs("logs", exist_ok=True)

        # Exporta CSV normalizado
        df.to_csv(
            "outputs/famosos_normalizados.csv",
            index=False,
            encoding="utf-8-sig"
        )

        # Guarda archivo log
        with open("logs/log.txt", "w") as f:

            for linea in log:

                f.write(linea + "\n")

        # Mensaje final
        print("Proceso terminado. Revisa outputs y logs.")

    except Exception as e:

        # Captura errores generales
        print(f"Error: {e}")