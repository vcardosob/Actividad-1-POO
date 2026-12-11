"""
Ejercicio 6.8. Lectura de archivos
Programa con interfaz gráfica que lee el archivo de texto prueba.txt, línea
por línea, y muestra su contenido en la ventana. El archivo debe estar en la
misma carpeta que este programa. Si no se puede leer, se muestra un mensaje.
"""

import os
import tkinter as tk

# Archivo de texto a leer (en la misma carpeta que el programa)
NOMBRE_ARCHIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prueba.txt")


class LeerArchivo:
    """Lee los datos presentes en un archivo de texto con extensión .txt."""

    def __init__(self, nombre_archivo: str = NOMBRE_ARCHIVO):
        self.nombre_archivo = nombre_archivo  # Archivo de texto a leer

    def leer(self) -> list:
        """Lee el archivo línea por línea y retorna la lista de líneas.
        Lanza OSError si no se puede leer el archivo."""
        lineas = []
        archivo = open(self.nombre_archivo, "r", encoding="utf-8")  # Abre el flujo
        try:
            linea = archivo.readline()               # Lee la primera línea
            while linea != "":                       # "" indica fin del archivo
                lineas.append(linea.rstrip("\r\n"))  # Guarda la línea leída
                linea = archivo.readline()           # Lee la siguiente línea
        finally:
            archivo.close()                          # Cierra el archivo
        return lineas


class VentanaPrincipal(tk.Tk):
    """Ventana que muestra el contenido del archivo de texto."""

    def __init__(self):
        super().__init__()
        self.title("Lectura de archivos")
        self.resizable(False, False)
        ancho, alto = 460, 340
        x = (self.winfo_screenwidth() - ancho) // 2
        y = (self.winfo_screenheight() - alto) // 2
        self.geometry(f"{ancho}x{alto}+{x}+{y}")
        self.inicio()

    def inicio(self):
        """Crea los componentes gráficos de la ventana."""
        self.archivo = tk.Label(self, text="Archivo: prueba.txt", anchor="w",
                                font=("TkDefaultFont", 10, "bold"))
        self.archivo.place(x=20, y=15, width=300, height=23)

        self.leer = tk.Button(self, text="Leer archivo", command=self.leer_archivo)
        self.leer.place(x=320, y=14, width=120, height=25)

        self.etiqueta_contenido = tk.Label(self, text="Contenido del archivo:", anchor="w")
        self.etiqueta_contenido.place(x=20, y=55, width=300, height=20)

        self.contenido = tk.Text(self, state="disabled", font="TkFixedFont",
                                 bg="white", relief="solid", borderwidth=1, wrap="word")
        self.contenido.tag_config("error", foreground="#c00000")
        self.contenido.place(x=20, y=78, width=400, height=240)
        self.barra = tk.Scrollbar(self, command=self.contenido.yview)
        self.barra.place(x=420, y=78, width=18, height=240)
        self.contenido.config(yscrollcommand=self.barra.set)

    def leer_archivo(self):
        """Evento del botón Leer archivo."""
        self.contenido.config(state="normal")
        self.contenido.delete("1.0", tk.END)
        try:
            lineas = LeerArchivo().leer()
            self.contenido.insert(tk.END, "\n".join(lineas))
        except (OSError, UnicodeDecodeError):  # No se pudo leer el archivo
            self.contenido.insert(tk.END, "No se pudo leer el archivo.", "error")
        self.contenido.config(state="disabled")


class Principal:
    """Punto de ingreso al programa de lectura de archivos."""

    @staticmethod
    def main():
        mi_ventana_principal = VentanaPrincipal()  # Crea la ventana principal
        mi_ventana_principal.mainloop()            # Deja la ventana visible


if __name__ == "__main__":
    Principal.main()
