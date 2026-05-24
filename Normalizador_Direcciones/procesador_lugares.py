import pandas as pd
import os

# Función principal que procesa el archivo de lugares
def procesar_archivo_lugares(ruta):

    try:

        # Lista para guardar mensajes del log
        log = []

        # Listas que almacenarán las tablas normalizadas
        lugares = []
        georeferencias = []
        direcciones = []

        # Lee el archivo TXT utilizando ";" como separador
        # y latin-1 para evitar errores de codificación
        df = pd.read_csv(ruta, sep=";", encoding="latin-1")

        # Cantidad inicial de registros
        antes = len(df)

        # Elimina registros duplicados
        df = df.drop_duplicates()

        # Cantidad final de registros
        despues = len(df)

        # Registro de cambios realizados
        log.append(f"Registros antes: {antes}")
        log.append(f"Registros después: {despues}")
        log.append(f"Duplicados eliminados: {antes - despues}")

        # ID incremental para relacionar tablas
        id_actual = 1

        # Recorre cada fila del dataset
        for _, fila in df.iterrows():

            # Limpieza y normalización de texto
            nombre = str(fila["Nombre del lugar"]).strip().upper()

            direccion = str(fila["Dirección Completa"]).strip().upper()

            georef = str(fila["Georeferencia"]).strip()

            # Divide latitud y longitud
            partes_geo = georef.split(",")

            # Valida si la georeferencia tiene dos valores
            if len(partes_geo) == 2:

                latitud = partes_geo[0].strip()
                longitud = partes_geo[1].strip()

            else:

                # Valores por defecto si la georeferencia es inválida
                latitud = "N/A"
                longitud = "N/A"

            # Divide la dirección usando comas
            partes_direccion = direccion.split(",")

            # Obtiene país
            pais = partes_direccion[-1].strip() if len(partes_direccion) >= 1 else "N/A"

            # Obtiene ciudad/estado/provincia
            ciudad_estado = partes_direccion[-2].strip() if len(partes_direccion) >= 2 else "N/A"

            # Obtiene calle completa
            calle_completa = partes_direccion[0].strip() if len(partes_direccion) >= 1 else "N/A"

            # Intenta separar número y nombre de calle
            partes_calle = calle_completa.split(" ", 1)

            # Verifica si la dirección comienza con un número
            if len(partes_calle) == 2 and partes_calle[0][0].isdigit():

                numero_calle = partes_calle[0]
                nombre_calle = partes_calle[1]

            else:

                # Si no existe número, asigna N/A
                numero_calle = "N/A"
                nombre_calle = calle_completa

            # Tabla lugares
            lugares.append({
                "ID": id_actual,
                "NOMBRE_LUGAR": nombre
            })

            # Tabla georeferencias
            georeferencias.append({
                "ID": id_actual,
                "LATITUD": latitud,
                "LONGITUD": longitud
            })

            # Tabla direcciones
            direcciones.append({
                "ID": id_actual,
                "NOMBRE_CALLE": nombre_calle,
                "NUMERO_CALLE": numero_calle,
                "CIUDAD_ESTADO_PROVINCIA": ciudad_estado,
                "PAIS": pais
            })

            # Incrementa el ID para el siguiente registro
            id_actual += 1

        # Convierte listas a DataFrames
        df_lugares = pd.DataFrame(lugares)

        df_georef = pd.DataFrame(georeferencias)

        df_direcciones = pd.DataFrame(direcciones)

        # Crea carpetas de salida si no existen
        os.makedirs("outputs", exist_ok=True)

        os.makedirs("logs", exist_ok=True)

        # Exporta tabla lugares
        df_lugares.to_csv(
            "outputs/lugares.csv",
            index=False,
            encoding="utf-8-sig"
        )

        # Exporta tabla georeferencias
        df_georef.to_csv(
            "outputs/georeferencias.csv",
            index=False,
            encoding="utf-8-sig"
        )

        # Exporta tabla direcciones
        df_direcciones.to_csv(
            "outputs/direcciones.csv",
            index=False,
            encoding="utf-8-sig"
        )

        # Guarda archivo log
        with open("logs/log.txt", "w", encoding="utf-8") as f:

            for linea in log:
                f.write(linea + "\n")

        # Mensaje final
        print("Proceso terminado. Revisa outputs y logs.")

    except Exception as e:

        # Captura errores del programa
        print(f"Error: {e}")