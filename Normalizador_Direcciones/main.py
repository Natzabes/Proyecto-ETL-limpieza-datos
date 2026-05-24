from tkinter import Tk, filedialog
from procesador_lugares import procesar_archivo_lugares

# Crea ventana principal de tkinter
root = Tk()

# Oculta la ventana principal
root.withdraw()

# Abre explorador para seleccionar archivo TXT
archivo = filedialog.askopenfilename(
    title="Selecciona un archivo TXT"
)

# Verifica si el usuario canceló la selección
if not archivo:

    print("No se seleccionó ningún archivo.")

# Verifica si el archivo seleccionado es .txt
elif not archivo.lower().endswith(".txt"):

    print("El archivo seleccionado no es un archivo .txt válido.")

# Ejecuta el procesamiento del archivo
else:

    procesar_archivo_lugares(archivo)